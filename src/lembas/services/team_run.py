"""A chat's team, on this server (harness spec 3.2.0, team.md).

`services/team.py` is the rules on plain data. This module is everything a
team is *made of* here, and it applies those rules and nothing of its own:

- **The rows.** `teams` (the lead's goal and what waits for it), `team_agents`
  (one per member: name, manager, role, state, the hidden chat it works in)
  and `team_messages` (the room, numbered from 1 per team). A team is keyed by
  its lead chat. Every operation loads the team from them into a
  `team.Team`, applies one rule, writes back what changed and carries out the
  `Effect`s the rule left: start an agent's turn, deliver a message into one
  that is running, stop one.

- **The members** run on the job machinery `services/subagent.py` already has
  (team.md §4): a hidden, temporary, unattended chat each, made by
  `subagent._create_child` under its manager's chat -- so it inherits the
  manager's narrowing, grants and effort, cannot ask anybody anything, and is
  bounded by the subagent settings like every helper. A turn is started with
  `wake.wake_chat`; a message to a member that is working is queued into its
  chat and taken in at its next step boundary by `generation._inject`, as a
  job's note is (§7). A member is not a `chat_jobs` row: the spec says members
  are not jobs to the model, and `job_list` must not show them.

- **The supervisor.** One task per team while anything in it works or waits,
  polling as the job watcher does (`subagent.POLL_SECONDS`): a member whose
  turn ended has its final reply posted as its report, which wakes its
  manager; a member past the subagent wall clock is stopped and reports as
  `budget`; a freed slot starts the next waiting agent, the lead first.

- **The refusals at the call.** The tool list never changes during a session
  (context.md §10 rule 4), so a manager's work calls (§6), `task` past the
  size (§3) and a team tool whose requirement is not met (§2) are answered at
  the call, from `refusal_for_call` in `tools/run.py` and from `task` itself.

Nothing here is said to a person in the spec's words; the UI's strings are
translated where they are shown (`api/chats.py`, the Team panel).
"""

from __future__ import annotations

import asyncio
import contextlib
import logging
import time
from datetime import UTC, datetime
from typing import TYPE_CHECKING, Any

from sqlalchemy import select

from lembas.db.models import (
    KIND_AGENT,
    KIND_TASK,
    ROLE_ASSISTANT,
    Chat,
    Message,
    TeamAgent,
    TeamMessage,
    User,
)
from lembas.db.models import Team as TeamRow
from lembas.db.session import session_scope
from lembas.services import settings_store
from lembas.services import team as rules

if TYPE_CHECKING:  # pragma: no cover - typing only
    from lembas.services.tools import ToolContext, ToolDef, ToolOutcome

log = logging.getLogger(__name__)

POLL_SECONDS = 1.0

_LOCKS: dict[str, asyncio.Lock] = {}
_SUPERVISORS: dict[str, asyncio.Task] = {}
# Member chats stopped at the wall clock, so their report says `budget`.
_OVERRUN: set[str] = set()
# Spec 3.4.0: each member chat's context use as its last round left it
# (`{used, window}`), read into the tree and `team_whoami`; written to its row
# with the next operation.
_CONTEXT: dict[str, dict[str, int]] = {}


def clear() -> None:
    """For tests: the in-process state of every team."""
    for task in list(_SUPERVISORS.values()):
        task.cancel()
    _SUPERVISORS.clear()
    _LOCKS.clear()
    _OVERRUN.clear()
    _CONTEXT.clear()


def _lock(lead_id: str) -> asyncio.Lock:
    lock = _LOCKS.get(lead_id)
    if lock is None:
        lock = _LOCKS[lead_id] = asyncio.Lock()
    return lock


def _now() -> datetime:
    return datetime.now(UTC)


def _epoch(value: datetime | None) -> float | None:
    if value is None:
        return None
    if value.tzinfo is None:
        value = value.replace(tzinfo=UTC)
    return value.timestamp()


# --- The setting and when a team is offered (team.md §2) ------------------------------
def model_parallel(model) -> int | None:
    """How many requests a model serves at once (spec 3.2.0 `capacity.parallel`):
    `Model.parallel_limit()` -- its `parallel`, else 1 for a model that serves
    one at a time, else None (no limit: a hosted API)."""
    if model is None:
        return None
    limit = getattr(model, "parallel_limit", None)
    if callable(limit):
        return limit()
    parallel = getattr(model, "parallel", None)
    if parallel:
        return int(parallel)
    return 1 if getattr(model, "single_session", False) else None


def cap(db) -> int:
    """The instance's ceiling on a team's size (`subagents.team_cap`)."""
    return int(settings_store.subagents(db).get("team_cap") or rules.defaults()[2])


def setting(db, chat: Chat | None) -> tuple[int, int]:
    """The chat's `agents {min, max}` as it is read: the spec's defaults on a
    row older than teams, narrowed by a cap lowered under it."""
    if chat is None:
        return rules.read_setting(None, None, cap(db))
    return rules.read_setting(chat.agents_min, chat.agents_max, cap(db))


def user_default(db, user) -> tuple[int, int]:
    """This person's default for new chats (Settings), seeded with the spec's."""
    stored = ((getattr(user, "settings_json", None) or {}).get("agents")) or {}
    return rules.read_setting(stored.get("min"), stored.get("max"), cap(db))


def may_have_team(chat: Chat | None) -> bool:
    """A chat a person leads: not a helper's or a member's hidden chat, not an
    agent chat (whose team runs on its device, §11), and a schedule's only when
    the schedule asked for a team."""
    if chat is None:
        return True
    if (
        chat.kind == KIND_TASK
        and not getattr(chat, "parent_chat_id", None)
        and (getattr(chat, "agents_max", None) or 0) >= 2
    ):
        # A scheduled run whose schedule asked for a team (the size is set on
        # the run's chat by `schedule/runner.py` and nowhere else).
        return True
    return not (
        getattr(chat, "parent_chat_id", None)
        or getattr(chat, "unattended", False)
        or chat.kind in (KIND_TASK, KIND_AGENT)
    )


def subagents_allowed(db, user, model) -> bool:
    """Subagents enabled for a chat on this model: the instance's switch, the
    person's permission, and the model's subagent tool."""
    from lembas.security import permissions

    if not settings_store.subagents(db).get("enabled"):
        return False
    if model is None:
        return False
    capabilities = model.capabilities_json or {}
    if not capabilities.get("tools"):
        return False
    if not capabilities.get("tool_subagent", True):
        return False
    return bool(permissions.resolve(db, user).get("tools.subagent"))


def agent_offered(db, user) -> bool:
    """Spec 3.4.0 (subagents.md §14): an agent chat's subagents are its
    device's, on the person's models; offered where the instance has
    subagents switched on and the person may use them. The device runs them
    only when it lists `agents` and `tree` (`device_runs`)."""
    from lembas.security import permissions

    if user is None or not settings_store.subagents(db).get("enabled"):
        return False
    return bool(permissions.resolve(db, user).get("tools.subagent"))


def device_runs(chat: Chat | None) -> bool | None:
    """Whether an agent chat's device runs subagents (it lists `agents` and
    `tree`); None while it is not linked."""
    from lembas.services import device_link

    token = getattr(chat, "device_token_id", None)
    if not token or device_link.link_for(token) is None:
        return None
    return device_link.offers(token, "agents") and device_link.offers(token, "tree")


def offered(db, chat: Chat | None, user, model=None) -> bool:
    """Whether subagents -- the size setting, `task` and the team tools -- are
    offered in this chat (or, with no chat, a new one on `model`), harness spec
    3.3.0 subagents.md §4: subagents enabled, and at least one model that could
    serve as a subagent -- the chat's own, serving two requests at once, or any
    other usable model not on its one-model server. Kept for as long as the
    chat's system prompt is: a chat whose prompt was made with the team tools
    keeps them when the models change later (they then answer `one_request`)."""
    from lembas.services import chat as chat_service
    from lembas.services import subagents as subagents_rules

    if not may_have_team(chat):
        return False
    if model is None and chat is not None:
        model = chat_service.model_for(db, chat)
    if not subagents_allowed(db, user, model):
        return False
    if subagents_rules.offered_for(db, user, chat, model):
        return True
    return chat is not None and _prompt_had_team(chat)


def _prompt_had_team(chat: Chat) -> bool:
    for record in (getattr(chat, "system_frozen", None) or {}).values():
        if isinstance(record, dict) and record.get("team"):
            return True
    return False


# --- Who is calling ----------------------------------------------------------------
def member_row(db, chat_id: str) -> TeamAgent | None:
    """The member a hidden chat is, while it is on its team."""
    if not chat_id:
        return None
    return db.scalars(
        select(TeamAgent).where(TeamAgent.chat_id == chat_id, TeamAgent.left.is_(None))
    ).first()


def member_any(db, lead_id: str, name: str) -> TeamAgent | None:
    """A member by name, on the team or the latest that left under it -- for
    the person reading its conversation."""
    return db.scalars(
        select(TeamAgent)
        .where(TeamAgent.lead_chat_id == lead_id, TeamAgent.name == name)
        .order_by(TeamAgent.left.is_(None).desc(), TeamAgent.created_at.desc())
    ).first()


def whoami(db, chat: Chat | None) -> tuple[str, str] | None:
    """(the lead chat's id, the caller's name) for a chat in a team, or None."""
    if chat is None:
        return None
    if getattr(chat, "parent_chat_id", None):
        row = member_row(db, chat.id)
        return (row.lead_chat_id, row.name) if row is not None else None
    if may_have_team(chat):
        return chat.id, rules.LEAD
    return None


# --- Loading and saving a team -----------------------------------------------------
def _team_row(db, lead_id: str, *, create: bool = False) -> TeamRow | None:
    row = db.scalars(select(TeamRow).where(TeamRow.lead_chat_id == lead_id)).first()
    if row is None and create:
        row = TeamRow(lead_chat_id=lead_id, goal="", seq=0, data_json={})
        db.add(row)
        db.flush()
    return row


def _member_rows(db, lead_id: str) -> list[TeamAgent]:
    return list(
        db.scalars(
            select(TeamAgent)
            .where(TeamAgent.lead_chat_id == lead_id, TeamAgent.left.is_(None))
            .order_by(TeamAgent.position)
        )
    )


def _room_rows(db, lead_id: str) -> list[TeamMessage]:
    return list(
        db.scalars(
            select(TeamMessage)
            .where(TeamMessage.lead_chat_id == lead_id)
            .order_by(TeamMessage.n)
        )
    )


def _running(chat_id: str | None) -> bool:
    from lembas.services import generation as generation_service

    return bool(chat_id) and generation_service.running_for(chat_id) is not None


def _running_helpers(db, chat_ids: list[str]) -> int:
    """`task` helpers running in the team (they count toward the size, §3)."""
    from lembas.services import jobs as jobs_service

    return sum(len(jobs_service.running_for(db, chat_id)) for chat_id in chat_ids)


def load(db, lead_id: str) -> rules.Team | None:
    """The team of a lead chat as the rules see it, or None for no such chat."""
    from lembas.services import chat as chat_service
    from lembas.services import subagent as subagent_service
    from lembas.services import subagents as subagents_rules

    chat = db.get(Chat, lead_id)
    if chat is None:
        return None
    owner = db.get(User, chat.user_id)
    model = chat_service.model_for(db, chat)
    low, high = setting(db, chat)
    row = _team_row(db, lead_id)
    data = (row.data_json or {}) if row is not None else {}
    inbox = list(data.get("lead_inbox") or [])
    lead_state = rules.WORKING if _running(lead_id) else (rules.WAITING if inbox else rules.IDLE)
    lead = rules.Agent(
        rules.LEAD,
        state=lead_state,
        model=subagent_service.model_ref(model),
        inbox=inbox,
        waiting_since=int(data.get("lead_waiting_since") or 0),
        last_ended=data.get("lead_last_ended"),
        extra={"lead_id": lead_id, "chat_id": lead_id},
        id=rules.LEAD,
        mode=main_mode(chat),
        findings=list(data.get("lead_findings") or []),
        context=data.get("lead_context") or None,
    )
    team = rules.Team(
        min=low,
        max=high,
        offered=offered(db, chat, owner, model),
        parallel=model_parallel(model),
        single_session=False,
        serves=subagents_rules.offered_for(db, owner, chat, model) if owner else None,
        agents=[lead],
        goal=row.goal if row is not None else "",
        seq=row.seq if row is not None else 0,
        stopped_unsaid=list(data.get("stopped_unsaid") or []),
        id_seq=int(data.get("id_seq") or 0),
        request_seq=int(data.get("request_seq") or 0),
        requests=list(data.get("requests") or []),
        steps_sub=int(settings_store.subagents(db).get("max_rounds") or 0),
    )
    members = _member_rows(db, lead_id)
    # The slots of each other model a member runs on (spec 3.3.0: one the
    # person named): its own, not the lead's.
    for member in members:
        if member.model and member.model != lead.model and member.model not in team.model_slots:
            other = chat_service.model_row(
                db, chat_service.Speaker(member.model_id or "", member.connection_id)
            )
            team.model_slots[member.model] = model_parallel(other) if other else None
    for member in members:
        agent = _agent_of(member)
        if not agent.id:
            # A row from before spec 3.4.0: an id of its own, from its place.
            agent.id = f"{rules.spec()['names']['id_prefix']}{member.position}"
            team.id_seq = max(team.id_seq, member.position)
        _live(team, agent)
        team.agents.append(agent)
    for member in _ended_rows(db, lead_id):
        team.ended.append(_agent_of(member))
    _live(team, lead)
    chat_ids = [lead_id] + [m.chat_id for m in members if m.chat_id]
    team.helpers = [rules.LEAD] * _running_helpers(db, chat_ids)
    for entry in _room_rows(db, lead_id):
        team.room.append(
            rules.Post(
                n=entry.n,
                sender=entry.sender,
                to=list(entry.to_json or []),
                recipients=list(entry.recipients_json or []),
                text=entry.text,
                report=entry.report,
                created=_epoch(entry.created_at) or 0.0,
                kind=entry.kind or ("report" if entry.report else "message"),
            )
        )
    return team


def main_mode(chat: Chat) -> str:
    """The main agent's mode as the rules read it (subagents.md §7). A chat on
    this server never puts its own tools to the person -- what it may reach is
    the access resolver's -- so it is `auto` but in Plan mode, where it is
    `plan`. (An agent chat's main agent is the device's.)"""
    return "plan" if (getattr(chat, "agent_mode", "") or "") == "plan" else "auto"


def _live(team: rules.Team, agent: rules.Agent) -> None:
    """What is running now, onto an agent: its context use as its last round
    left it, and its progress (spec 3.4.0, progress.md) -- the running reply's
    phase, or `waiting_for_model` while it waits for a slot."""
    from lembas.services import generation as generation_service
    from lembas.services import progress as progress_service

    chat_id = agent.extra.get("chat_id") or ""
    if chat_id in _CONTEXT:
        agent.context = dict(_CONTEXT[chat_id])
    running = generation_service.running_for(chat_id) if chat_id else None
    if running is not None:
        agent.progress = progress_service.current(running)
    elif agent.state == rules.WAITING:
        since = int((agent.last_ended or time.time()) * 1000)
        agent.progress = {
            "phase": "waiting_for_model",
            "since": since,
            "model": agent.model or team.lead.model or "",
            "reason": "slots",
        }
    else:
        agent.progress = None


def _ended_rows(db, lead_id: str) -> list[TeamAgent]:
    """The subagents that ended (spec 3.4.0 keeps them in the tree), in the
    order they ended. Rows from before 3.4.0 (no id) are left out."""
    return list(
        db.scalars(
            select(TeamAgent)
            .where(
                TeamAgent.lead_chat_id == lead_id,
                TeamAgent.left.is_not(None),
                TeamAgent.agent_id != "",
            )
            .order_by(TeamAgent.left, TeamAgent.position)
        )
    )


def _agent_of(member: TeamAgent) -> rules.Agent:
    state = member.state
    if member.left is not None and state not in rules.ENDED:
        state = rules.STOPPED
    return rules.Agent(
        name=member.name,
        manager=member.manager,
        role=member.role,
        may_lead=member.may_lead,
        agent=member.agent,
        model=member.model,
        state=state,
        goal=member.goal,
        order=member.position,
        waiting_since=member.waiting_since,
        inbox=list(member.inbox_json or []),
        last_ended=_epoch(member.last_ended),
        extra={"row_id": member.id, "chat_id": member.chat_id},
        id=member.agent_id or "",
        task=member.task or "",
        mode=member.mode or "",
        request=list(member.request_json or []),
        grants=list(member.grants_json or []),
        findings=list(member.findings_json or []),
        context=dict(member.context_json) if member.context_json else None,
        ended_at=_epoch(member.left),
        moved_from=member.moved_from or "",
    )


def _write_agent(member: TeamAgent, agent: rules.Agent) -> None:
    """The fields an operation may change, onto the member's row."""
    if member.state != agent.state and agent.state == rules.WORKING:
        member.run_started = _now()
    member.state = agent.state
    member.manager = agent.manager or rules.LEAD
    member.role = agent.role
    member.inbox_json = list(agent.inbox)
    member.waiting_since = agent.waiting_since
    member.goal = agent.goal
    member.agent_id = agent.id or member.agent_id
    member.task = agent.task
    member.mode = agent.mode
    member.request_json = list(agent.request)
    member.grants_json = list(agent.grants)
    member.findings_json = list(agent.findings)
    member.context_json = dict(agent.context or {})
    member.moved_from = agent.moved_from
    if agent.last_ended is not None:
        member.last_ended = datetime.fromtimestamp(agent.last_ended, UTC)


def save(db, lead_id: str, team: rules.Team) -> None:
    """Write back what an operation changed: the members' states and inboxes,
    those that left, new room messages, the team's own fields. New members
    are written by `_add_member` before this, with their rows' ids."""
    row = _team_row(db, lead_id, create=True)
    row.goal = team.goal
    row.seq = team.seq
    lead = team.lead
    row.data_json = {
        **(row.data_json or {}),
        "lead_inbox": list(lead.inbox),
        "lead_waiting_since": lead.waiting_since,
        "lead_last_ended": lead.last_ended,
        "stopped_unsaid": list(team.stopped_unsaid),
        "id_seq": team.id_seq,
        "request_seq": team.request_seq,
        "requests": list(team.requests),
        "lead_findings": list(lead.findings),
        "lead_context": dict(lead.context or {}),
    }
    present = {a.extra.get("row_id"): a for a in team.members() if a.extra.get("row_id")}
    ended = {a.extra.get("row_id"): a for a in team.ended if a.extra.get("row_id")}
    for member in _member_rows(db, lead_id):
        agent = present.get(member.id)
        if agent is None:
            gone = ended.get(member.id)
            member.left = _now()
            member.state = gone.state if gone is not None else rules.STOPPED
            member.inbox_json = []
            if gone is not None:
                member.findings_json = list(gone.findings)
                member.moved_from = gone.moved_from
            continue
        _write_agent(member, agent)
    stored = {m.n for m in _room_rows(db, lead_id)}
    for entry in team.room:
        if entry.n in stored:
            continue
        db.add(
            TeamMessage(
                lead_chat_id=lead_id,
                n=entry.n,
                sender=entry.sender,
                to_json=list(entry.to),
                recipients_json=list(entry.recipients),
                text=entry.text,
                report=entry.report,
                kind=entry.kind or ("report" if entry.report else "message"),
            )
        )
    db.commit()


def _chat_of(db, lead_id: str, name: str) -> str:
    if name == rules.LEAD:
        return lead_id
    row = db.scalars(
        select(TeamAgent).where(
            TeamAgent.lead_chat_id == lead_id, TeamAgent.name == name, TeamAgent.left.is_(None)
        )
    ).first()
    return (row.chat_id or "") if row is not None else ""


# --- Carrying out the effects ---------------------------------------------------------
MARKS = ("[Team message from ", "[Team report from ")


async def _deliver(chat_id: str, text: str) -> None:
    """A message into an agent's running turn: queued into its chat and taken
    in at its next step boundary. Several waiting at one boundary go in one
    user message, in room order, a blank line between (§7) -- so a message
    joins a team message already waiting there rather than queueing behind
    it, where `_inject` would take one per round."""
    from lembas.services import wake as wake_service

    async with wake_service.lock_for(chat_id):
        if _running(chat_id):
            with session_scope() as db:
                waiting = db.scalars(
                    select(Message)
                    .where(
                        Message.chat_id == chat_id,
                        Message.queued.is_(True),
                        Message.machine.is_(True),
                    )
                    .order_by(Message.created_at.desc())
                    .limit(1)
                ).first()
                if waiting is not None and (waiting.content or "").startswith(MARKS):
                    waiting.content = f"{waiting.content}\n\n{text}"
                    db.commit()
                    return
    await wake_service.wake_chat(chat_id, text)


async def _start(chat_id: str, texts: list[str]) -> None:
    from lembas.services import wake as wake_service

    if texts:
        await wake_service.wake_chat(chat_id, "\n\n".join(texts))


async def _stop_chat(chat_id: str) -> None:
    """A member leaves: its turn stops where it is, and what waited for it is
    dropped (§9)."""
    from lembas.services import generation as generation_service

    running = generation_service.running_for(chat_id)
    if running is not None:
        generation_service.request_stop(running.message_id)
    with session_scope() as db:
        for row in db.scalars(
            select(Message).where(Message.chat_id == chat_id, Message.queued.is_(True))
        ):
            db.delete(row)
        db.commit()


def _end_turn(chat_id: str) -> None:
    """The turn running in a member's chat ends once its round is over."""
    from lembas.services import generation as generation_service

    running = generation_service.running_for(chat_id)
    if running is not None:
        running.end_after_round = True


async def _apply(lead_id: str, effects: list[rules.Effect], chats: list[str]) -> None:
    for effect, chat_id in zip(effects, chats, strict=True):
        if not chat_id:
            continue
        try:
            if effect.kind == "deliver":
                await _deliver(chat_id, effect.texts[0])
            elif effect.kind == "start":
                await _start(chat_id, effect.texts)
            elif effect.kind == "stop":
                await _stop_chat(chat_id)
            elif effect.kind == "end":
                _end_turn(chat_id)
            elif effect.kind == "final":
                # Its context is full: this turn ends after the step, and the
                # text waits in its chat as the one final turn (§9).
                _end_turn(chat_id)
                from lembas.services import wake as wake_service

                await wake_service.wake_chat(chat_id, effect.texts[0])
        except Exception:  # one agent that cannot be reached must not stop the rest
            log.exception("team %s: could not %s %s", lead_id, effect.kind, effect.name)
    _bump(lead_id)


def _chats_for(db, lead_id: str, team: rules.Team, effects: list[rules.Effect]) -> list[str]:
    """The chat each effect's agent works in, read before its row may leave --
    one per effect, since a replacement and the one it replaces share a name."""
    out: list[str] = []
    for effect in effects:
        agent = team.get(effect.name)
        if effect.kind in ("stop", "end") or agent is None:
            # One that ended: the latest of that name, not a replacement.
            agent = next((a for a in reversed(team.ended) if a.name == effect.name), agent)
        chat_id = (agent.extra.get("chat_id") if agent is not None else "") or ""
        out.append(chat_id or _chat_of(db, lead_id, effect.name))
    return out


# A counter per team, so the Team panel and the stream know something moved.
_VERSIONS: dict[str, int] = {}


def _bump(lead_id: str) -> None:
    _VERSIONS[lead_id] = _VERSIONS.get(lead_id, 0) + 1


def version(lead_id: str) -> int:
    return _VERSIONS.get(lead_id, 0)


async def operate(lead_id: str, change) -> Any:
    """Load the team, sync it with what is running, apply `change(db, team)`
    under the team's lock, save, and carry out the effects. Returns what
    `change` returned."""
    async with _lock(lead_id):
        with session_scope() as db:
            team = load(db, lead_id)
            if team is None:
                return None
            _sync(db, team)
            result = change(db, team)
            effects = list(team.effects)
            team.effects.clear()
            chats = _chats_for(db, lead_id, team, effects)
            save(db, lead_id, team)
        await _apply(lead_id, effects, chats)
    if _needs_watching(lead_id):
        ensure_supervisor(lead_id)
    return result


# --- Keeping the rules in step with what runs ------------------------------------------
def _end_reason(message: Message | None) -> str:
    """How a member's turn ended, in the spec's words (`team.texts.ended`)."""
    if message is None:
        return "error — the reply could not be found"
    if message.error:
        return f"error — {message.error}"
    for event in message.tool_calls_json or []:
        if not isinstance(event, dict) or event.get("status") != "error":
            continue
        said = str(event.get("error") or "")
        if event.get("kind") == "agent" and "rounds of tool calls" in said:
            return "steps"
        if event.get("name") == "budget" and said.startswith("Stopped at the"):
            return "budget"
    return "stop"


def _harvest(db, chat_id: str) -> tuple[str, str]:
    message = db.scalars(
        select(Message)
        .where(Message.chat_id == chat_id, Message.role == ROLE_ASSISTANT)
        .order_by(Message.created_at.desc(), Message.id.desc())
        .limit(1)
    ).first()
    reply = (message.content or "").strip() if message is not None else ""
    reason = _end_reason(message)
    if chat_id in _OVERRUN:
        _OVERRUN.discard(chat_id)
        reason = "budget"
    return reply, reason


def _sync(db, team: rules.Team) -> None:
    """Bring the rules' view up to what is running: a member whose turn has
    ended finishes (its reply is its report), a member past the wall clock is
    stopped, a member a queued message started again is working, and a freed
    slot goes to whoever waits."""
    from lembas.services import generation as generation_service
    from lembas.services import wake as wake_service

    wall = float(settings_store.subagents(db)["wall_seconds"])
    now = time.time()
    for agent in list(team.members()):
        chat_id = agent.extra.get("chat_id") or ""
        if not chat_id or db.get(Chat, chat_id) is None:
            if agent.state == rules.WORKING:
                rules.finish(team, agent.name, "", "error — its conversation is gone", now=now)
            continue
        running = generation_service.running_for(chat_id)
        if agent.state == rules.PAUSED:
            # Its final turn (§9): waiting in the queue or running, it is
            # paused; once it has ended, it is out of context.
            if running is None and not wake_service.queued_count(chat_id):
                reply, _reason = _harvest(db, chat_id)
                rules.finish(team, agent.name, reply, now=now)
            continue
        if agent.state == rules.WORKING:
            if running is not None:
                row = db.get(TeamAgent, agent.extra.get("row_id"))
                started = _epoch(row.run_started) if row is not None else None
                if started is not None and now - started > wall and chat_id not in _OVERRUN:
                    _OVERRUN.add(chat_id)
                    generation_service.request_stop(running.message_id)
                continue
            if wake_service.queued_count(chat_id):
                # A message waits that the turn did not take in: the queue's
                # own drain is starting it again, as the same turn's work.
                continue
            reply, reason = _harvest(db, chat_id)
            rules.finish(team, agent.name, reply, reason, now=now)
        elif running is not None:
            # Started again by its queue's own drain: working, and what waited
            # for its next turn goes into this one.
            agent.state = rules.WORKING
            for text in agent.inbox:
                team.effects.append(rules.Effect("deliver", agent.name, [text]))
            agent.inbox = []
    rules.schedule(team)


def note_context(generation) -> None:
    """A member's context use as this round left it (spec 3.4.0): read into
    the tree, `team_whoami` and the pause below."""
    window = int(getattr(generation, "context_limit", 0) or 0)
    used = int(getattr(generation, "context_tokens", 0) or 0) or int(
        getattr(generation, "prompt_estimate", 0) or 0
    )
    if window > 0:
        _CONTEXT[generation.chat_id] = {"used": used, "window": window}


def context_full(generation) -> bool:
    """Whether a member's context has reached `team.context.pause_at` of its
    model's window (subagents.md §9)."""
    seen = _CONTEXT.get(generation.chat_id)
    if not seen or seen["window"] <= 0:
        return False
    return seen["used"] >= float(rules.spec()["context"]["pause_at"]) * seen["window"]


def is_paused(db, chat_id: str) -> bool:
    row = member_row(db, chat_id)
    return row is not None and row.state == rules.PAUSED


async def pause_member(chat_id: str) -> bool:
    """Its context is full: paused, its turn ends after this step, and its
    one final turn waits (the `final` effect). False when it is no member or
    already paused."""
    with session_scope() as db:
        row = member_row(db, chat_id)
        if row is None or row.state == rules.PAUSED:
            return False
        lead_id, name = row.lead_chat_id, row.name
    result = await operate(lead_id, lambda db, team: bool(rules.pause(team, name)))
    return bool(result)


def _needs_watching(lead_id: str) -> bool:
    with session_scope() as db:
        rows = _member_rows(db, lead_id)
        if any(r.state in (rules.WORKING, rules.WAITING, rules.PAUSED) for r in rows):
            return True
        row = _team_row(db, lead_id)
        return bool(row is not None and (row.data_json or {}).get("lead_inbox"))


def ensure_supervisor(lead_id: str) -> None:
    task = _SUPERVISORS.get(lead_id)
    if task is not None and not task.done():
        return
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        return
    _SUPERVISORS[lead_id] = loop.create_task(_supervise(lead_id))


async def _supervise(lead_id: str) -> None:
    try:
        while True:
            await asyncio.sleep(POLL_SECONDS)
            try:
                await operate(lead_id, lambda db, team: None)
            except Exception:  # a supervisor that dies silently is worse
                log.exception("team %s: supervision failed", lead_id)
            if not _needs_watching(lead_id):
                return
    finally:
        _SUPERVISORS.pop(lead_id, None)


# --- The tools ----------------------------------------------------------------------
def _outcome(text: str, event: dict[str, Any]) -> ToolOutcome:
    from lembas.services.tools import ToolOutcome

    return ToolOutcome(text, event)


def _event(name: str, text: str, query: str, *, ok: bool = True) -> dict[str, Any]:
    event = {"name": name, "status": "ok" if ok else "error", "query": query[:120], "text": text}
    if not ok:
        event["error"] = text[:300]
    return event


def _caller(context: ToolContext) -> tuple[str, str] | None:
    with session_scope() as db:
        chat = db.get(Chat, context.chat_id) if context.chat_id else None
        found = whoami(db, chat)
    return found


def _new_member(db, lead_id: str, by: str, agent: rules.Agent, owner: User, model) -> None:
    """The member's hidden chat and row, made under its manager's chat."""
    from lembas.services import subagent as subagent_service

    # Under its parent's chat (spec 3.4.0: the main agent places it), so it
    # inherits that chat's narrowing, as a helper does its caller's.
    manager_chat = db.get(Chat, _chat_of(db, lead_id, agent.manager or by) or lead_id)
    child = subagent_service._create_child(
        db,
        manager_chat,
        title=f"{agent.name}: {agent.role}"[:200],
        write=agent.agent == subagent_service.AGENT_GENERAL,
        agent=agent.agent,
        model=model,
    )
    scope = dict(child.scope_json or {})
    scope["team"] = {"lead": lead_id, "name": agent.name}
    child.scope_json = scope
    row = TeamAgent(
        lead_chat_id=lead_id,
        name=agent.name,
        manager=agent.manager or by,
        role=agent.role,
        may_lead=agent.may_lead,
        agent=agent.agent,
        model=agent.model,
        agent_id=agent.id,
        task=agent.task,
        mode=agent.mode,
        request_json=list(agent.request),
        model_id=child.model_id or "",
        connection_id=child.connection_id,
        chat_id=child.id,
        state=agent.state,
        goal=agent.goal,
        position=agent.order,
        waiting_since=agent.waiting_since,
        inbox_json=list(agent.inbox),
        run_started=_now() if agent.state == rules.WORKING else None,
    )
    db.add(row)
    db.flush()
    agent.extra = {"row_id": row.id, "chat_id": child.id}


async def _run_team_add(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    from lembas.services import chat as chat_service
    from lembas.services import subagent as subagent_service
    from lembas.services import tools as tools_service

    who = _caller(context)
    if who is None:
        text = rules.spec()["unavailable"]["one_agent"]
        return _outcome(text, _event("team_add", text, "", ok=False))
    lead_id, by = who
    wanted_agent = str(args.get("agent") or "").strip() or subagent_service.AGENT_GENERAL
    name = str(args.get("name") or "")
    if wanted_agent not in subagent_service.AGENTS:
        text = (
            f"There is no subagent called {wanted_agent!r} here. The agents are: "
            + "; ".join(f"{n} — {d}" for n, d in tools_service.HELPER_AGENTS)
            + "."
        )
        return _outcome(text, _event("team_add", text, name, ok=False))
    with session_scope() as db:
        caller_chat = db.get(Chat, context.chat_id)
        owner = db.get(User, caller_chat.user_id) if caller_chat is not None else None
        if caller_chat is None or owner is None:
            text = "That conversation no longer exists."
            return _outcome(text, _event("team_add", text, name, ok=False))
        # The model (harness spec 3.3.0, subagents.md §2-3): the session's --
        # the lead chat's -- unless the person named another there.
        from lembas.services import subagents as subagents_rules

        lead_chat = db.get(Chat, lead_id) or caller_chat
        session_model = chat_service.model_for(db, lead_chat)
        model = None
        wanted_model = str(args.get("model") or "").strip()
        if wanted_model:
            model = subagents_rules.pick(db, owner, caller_chat, wanted_model)
            if model is None:
                text = (
                    f"There is no model called {wanted_model!r} that this chat may use. "
                    "Leave `model` out to run the member on the session's own model."
                )
                return _outcome(text, _event("team_add", text, name, ok=False))
            if session_model is not None and model.id == session_model.id:
                model = None
        # Said after the team's own refusals (`rules.add`), before anything
        # is added (team.md §4).
        model_refusal = subagents_rules.check(db, owner, lead_chat, model, session=session_model)
        if model is None and session_model is not None:
            # A member's default is the session's model, not its manager's.
            model = session_model
        if wanted_agent == subagent_service.AGENT_GENERAL:
            refusal = subagent_service.write_refusal(caller_chat)
            if refusal:
                return _outcome(refusal, _event("team_add", refusal, name, ok=False))
        ref = subagent_service.model_ref(
            model or chat_service.model_row(db, chat_service.speaker_for(db, caller_chat))
        )
        owner_id = owner.id
        model_id = model.id if model is not None else None

    def change(db, team: rules.Team):
        added = rules.add(
            team, by, {**args, "agent": wanted_agent}, model=ref, model_refusal=model_refusal
        )
        if added.agent is not None:
            owner_row = db.get(User, owner_id)
            from lembas.db.models import Model

            model_row = db.get(Model, model_id) if model_id else None
            _new_member(db, lead_id, by, added.agent, owner_row, model_row)
        return added

    added = await operate(lead_id, change)
    if added is None:
        text = "That conversation no longer exists."
        return _outcome(text, _event("team_add", text, name, ok=False))
    ok = added.agent is not None
    event = _event("team_add", added.text, name, ok=ok)
    if ok:
        event["detail"] = f"{name} · {wanted_agent} · {added.agent.role}"[:200]
    return _outcome(added.text, event)


async def _run_team_send(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    who = _caller(context)
    message = str(args.get("message") or "")
    if who is None:
        text = rules.spec()["unavailable"]["one_agent"]
        return _outcome(text, _event("team_send", text, "", ok=False))
    lead_id, by = who

    def change(db, team: rules.Team):
        text, delivered = rules.send(team, by, args.get("to"), message, now=time.time())
        return text, bool(delivered)

    result = await operate(lead_id, change)
    text, ok = result if result is not None else ("That conversation no longer exists.", False)
    to = ", ".join(rules.normalise_to(args.get("to")))
    return _outcome(text, {**_event("team_send", text, to, ok=ok), "text": message})


async def _run_team_read(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    who = _caller(context)
    if who is None:
        text = rules.spec()["unavailable"]["one_agent"]
        return _outcome(text, _event("team_read", text, "", ok=False))
    lead_id, by = who
    try:
        since = max(int(args.get("since") or 0), 0)
    except (TypeError, ValueError):
        since = 0

    def change(db, team: rules.Team):
        if refused := rules.unmet(team, by):
            return refused, False
        text, _shown = rules.read_text(team, by, since, now=time.time())
        return text, True

    result = await operate(lead_id, change)
    text, ok = result if result is not None else ("That conversation no longer exists.", False)
    return _outcome(text, _event("team_read", text, f"since {since}", ok=ok))


async def _run_team_stop(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    who = _caller(context)
    name = str(args.get("name") or "")
    if who is None:
        text = rules.spec()["unavailable"]["one_agent"]
        return _outcome(text, _event("team_stop", text, name, ok=False))
    lead_id, by = who

    def change(db, team: rules.Team):
        text, names = rules.stop(team, by, name)
        return text, bool(names)

    result = await operate(lead_id, change)
    text, ok = result if result is not None else ("That conversation no longer exists.", False)
    return _outcome(text, _event("team_stop", text, name, ok=ok))


# --- Spec 3.4.0: the tools of the tree ---------------------------------------------------
async def _simple(context: ToolContext, tool: str, query: str, change) -> ToolOutcome:
    """Run `change(db, team, by)` -> (text, ok) under the team's lock."""
    who = _caller(context)
    if who is None:
        text = rules.spec()["unavailable"]["one_agent"]
        return _outcome(text, _event(tool, text, query, ok=False))
    lead_id, by = who

    def wrapped(db, team: rules.Team):
        if refused := rules.unmet(team, by):
            return refused, False
        return change(db, team, by)

    result = await operate(lead_id, wrapped)
    text, ok = result if result is not None else ("That conversation no longer exists.", False)
    return _outcome(text, _event(tool, text, query, ok=ok))


def _said(text: str, key: str, **values) -> bool:
    """Whether `text` is the spec's text `key` (so a refusal reads as one)."""
    return text == rules._say(key, **values) if values else text == rules.texts()[key]


async def _run_team_whoami(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    return await _simple(
        context, "team_whoami", "", lambda db, team, by: (rules.whoami(team, by), True)
    )


async def _run_team_findings(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    action = str(args.get("action") or "read").strip()

    def change(db, team, by):
        if action == "write":
            text = str(args.get("text") or "").strip()
            if not text:
                return "team_findings write needs `text`: the finding.", False
            return rules.note_finding(team, by, text, now=time.time()), True
        said = rules.read_findings(team, by, str(args.get("of") or "").strip())
        return said, not said.startswith(("You may read only", "No agent called"))

    return await _simple(context, "team_findings", f"{action} {args.get('of') or ''}".strip(),
                         change)


async def _run_team_finish(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    def change(db, team, by):
        text, delivered = rules.finish_task(team, by, str(args.get("report") or ""),
                                            now=time.time())
        return text, bool(delivered)

    return await _simple(context, "team_finish", "", change)


async def _run_team_request(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    from lembas.services import tools as tools_service

    tool = str(args.get("tool") or "").strip()
    known = tools_service.REGISTRY.get(tool)
    spec_risk = str((rules.harness_spec.tools().get(tool) or {}).get("risk") or "")
    risk = spec_risk or (known.risk if known is not None else "")

    def change(db, team, by):
        text, delivered = rules.request(team, by, args, risk, now=time.time())
        return text, bool(delivered)

    return await _simple(context, "team_request", f"{tool} {args.get('pattern') or ''}", change)


async def _run_team_decide(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    def change(db, team, by):
        text, delivered = rules.decide(team, by, args, permission=rules.permission_key,
                                       now=time.time())
        return text, bool(delivered)

    return await _simple(context, "team_decide", str(args.get("id") or ""), change)


async def _run_team_assign(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    def change(db, team, by):
        text, delivered = rules.assign(team, by, args, now=time.time())
        return text, bool(delivered)

    return await _simple(context, "team_assign", str(args.get("name") or ""), change)


async def _run_team_replace(context: ToolContext, args: dict[str, Any]) -> ToolOutcome:
    """`team_replace`: the old one ends; the new one gets a hidden chat of its
    own, on the old one's model, under its parent."""
    from lembas.db.models import Model

    with session_scope() as db:
        caller_chat = db.get(Chat, context.chat_id)
        owner_id = caller_chat.user_id if caller_chat is not None else ""

    def change(db, team, by):
        added = rules.replace(team, by, args, now=time.time())
        if added.agent is None:
            return added.text, False
        old = next((a for a in reversed(team.ended) if a.name == added.agent.name), None)
        row = db.get(TeamAgent, old.extra.get("row_id")) if old is not None else None
        model_row = None
        if row is not None and row.model_id:
            model_row = db.scalars(
                select(Model).where(
                    Model.model_id == row.model_id, Model.connection_id == row.connection_id
                )
            ).first()
        lead_id = team.lead.extra.get("lead_id") or ""
        _new_member(db, lead_id, rules.LEAD, added.agent, db.get(User, owner_id), model_row)
        return added.text, True

    return await _simple(context, "team_replace", str(args.get("name") or ""), change)


# The team tools whose answer only reads.
READING = frozenset({"team_read", "team_whoami"})


def tool_defs(*, lead: bool = True, request: bool = False) -> list[ToolDef]:
    """The team tools as the spec defines them (spec 3.4.0, subagents.md §8):
    the main agent's, or a subagent's -- `team_request` only with request
    options. A sub-manager has a subagent's: it directs, it does not add."""
    from lembas.services.tools import (
        FAMILY_SUBAGENT,
        RISK_INTERACT,
        RISK_READ,
        ToolDef,
        spec_description,
        spec_parameters,
    )

    runners = {name: (RUNNERS[name], RISK_READ if name in READING else RISK_INTERACT)
               for name in RUNNERS}
    names = list(rules.LEAD_TOOLS) if lead else [
        *rules.MEMBER_TOOLS, *(["team_request"] if request else [])
    ]
    return [
        ToolDef(
            name=name,
            family=FAMILY_SUBAGENT,
            description=spec_description(name),
            parameters=spec_parameters(name),
            run=runners[name][0],
            risk=runners[name][1],
        )
        for name in names
    ]


RUNNERS = {
    "team_add": _run_team_add,
    "team_assign": _run_team_assign,
    "team_decide": _run_team_decide,
    "team_findings": _run_team_findings,
    "team_finish": _run_team_finish,
    "team_read": _run_team_read,
    "team_replace": _run_team_replace,
    "team_request": _run_team_request,
    "team_send": _run_team_send,
    "team_stop": _run_team_stop,
    "team_whoami": _run_team_whoami,
}


def defs_for(db, chat: Chat, user) -> list[ToolDef]:
    """The team tools this chat is offered: all four to a lead chat with a
    team offered, and to a member that may lead; two to any other member."""
    if getattr(chat, "parent_chat_id", None):
        row = member_row(db, chat.id)
        if row is None:
            return []
        return tool_defs(lead=False, request=bool(row.request_json))
    if offered(db, chat, user):
        return tool_defs(lead=True)
    return []


# --- Refusals at the call ------------------------------------------------------------
def refusal_for_call(context: ToolContext, tool, parsed: dict[str, Any] | None) -> str:
    """What a call answers instead of running, in a team: a manager's work
    (§6). "" for every call that runs. The team tools check their own
    requirement; `task` checks the size in `task_refusal`."""
    if tool.name in rules.TOOLS or not context.chat_id:
        return ""
    with session_scope() as db:
        chat = db.get(Chat, context.chat_id)
        who = whoami(db, chat)
        if who is None:
            return ""
        lead_id, by = who
        if by == rules.LEAD and not _member_rows(db, lead_id) and setting(db, chat)[0] < 2:
            # The common case, read cheaply: a chat with no team is a manager
            # only when its person asked for one from the start.
            return ""
        team = load(db, lead_id)
        if team is None:
            return ""
        risk = _mcp_risk(tool) or tool.risk
        if refused := rules.manager_refusal(team, by, tool.name, risk, parsed):
            return refused
        if by == rules.LEAD:
            return ""
        return delegation_refusal(team, by, tool, parsed)


def delegation_refusal(team: rules.Team, by: str, tool, parsed: dict[str, Any] | None) -> str:
    """Who decides a subagent's call (spec 3.4.0, subagents.md §7), judged by
    the spec's modes and default rules with the grants the main agent gave
    it: it runs, or it is refused with the spec's words. A call nobody in the
    tree could allow would go to the person -- a subagent here runs unattended,
    so it is refused, as `modes.json` `unattended` says."""
    agent = team.get(by)
    if agent is None or not agent.mode or tool.name in rules.TOOLS:
        return ""
    risk = _spec_class(tool)
    if risk in ("interact", "ask", ""):
        return ""
    args = parsed if isinstance(parsed, dict) else {}
    subject = str(args.get("command") or args.get("path") or args.get("file_path")
                  or args.get("url") or "")
    verdict = rules.who_decides(
        lambda mode, grants: rules.spec_evaluate(tool.name, risk, subject, mode, grants),
        mode=agent.mode,
        main=team.lead.mode or "auto",
        risk=risk,
        request=list(agent.request),
        grants=list(agent.grants),
        unattended=True,
    )
    return verdict.text if verdict.answer == "refused" else ""


def read_judge(context: ToolContext):
    """Whether this chat's `read` of a path would run without asking, as a
    function of the path -- or None where every read the resolver lets
    through runs (a chat that is no team member: its own tools are never put
    to the person). Spec 3.15.0 (filesystem.md, *A search does not read what
    `read` would ask about*): a member's `grep` returns no line of a file its
    `read` would not run, judged as `delegation_refusal` judges a `read`."""
    if not context.chat_id:
        return None
    with session_scope() as db:
        chat = db.get(Chat, context.chat_id)
        who = whoami(db, chat) if chat is not None else None
        if who is None or who[1] == rules.LEAD:
            return None
        team = load(db, who[0])
    if team is None:
        return None
    agent = team.get(who[1])
    if agent is None or not agent.mode:
        return None
    main = team.lead.mode or "auto"
    request, grants = list(agent.request), list(agent.grants)
    judged: dict[str, bool] = {}

    def may_read(path: str) -> bool:
        if path not in judged:
            verdict = rules.who_decides(
                lambda mode, given: rules.spec_evaluate("read", "read", path, mode, given),
                mode=agent.mode, main=main, risk="read", request=request, grants=grants,
                unattended=True,
            )
            judged[path] = verdict.answer == "run"
        return judged[path]

    return may_read


def _spec_class(tool) -> str:
    """A tool's risk class as the spec names it: the spec's own for a spec
    tool, else this server's (an MCP tool by its read-only hint)."""
    spec_risk = str((rules.harness_spec.tools().get(tool.name) or {}).get("risk") or "")
    return spec_risk or _mcp_risk(tool) or str(tool.risk or "")


def _mcp_risk(tool) -> str:
    """An MCP tool's class for the rules: `read` when it says `readOnlyHint`,
    else `execute` (team.md §6)."""
    from lembas.services.tools import FAMILY_MCP, gate_of

    if gate_of(tool.family) != FAMILY_MCP:
        return ""
    return "read" if tool.risk == "read" else "execute"


def task_refusal(db, chat: Chat) -> str:
    """What `task` (or a `job_send` that would start a finished helper again)
    answers while a team is offered and one more helper would pass `max`."""
    who = whoami(db, chat)
    if who is None:
        return ""
    team = load(db, who[0])
    if team is None:
        return ""
    return rules.task_refusal(team, who[1])


async def report_from_member(chat_id: str, text: str) -> str | None:
    """`report` from a team's member: a message to its manager, posted in the
    room and delivered with the message mark. None when the chat is no
    member (the job's own `report` then applies)."""
    with session_scope() as db:
        row = member_row(db, chat_id)
        if row is None:
            return None
        lead_id, name, manager = row.lead_chat_id, row.name, row.manager

    def change(db, team: rules.Team):
        text_, _delivered = rules.send(team, name, [manager], text, now=time.time())
        return text_

    result = await operate(lead_id, change)
    return result or ""


# --- The person -------------------------------------------------------------------------
async def person_stop(lead_id: str, name: str) -> list[str]:
    """The person stopped a member in the Team panel: it and those under it
    leave, and the lead is told in a note."""
    result = await operate(lead_id, lambda db, team: rules.person_stop(team, name))
    return result or []


def note_block(db, chat: Chat, tools: list[dict[str, Any]] | None) -> tuple[str, str]:
    """The size block for the lead's next note, and the state it tells -- or
    ("", state) when the team is not offered. `services/prefix.py` compares
    the state with what the lead was told."""
    names = {(t.get("function") or {}).get("name") for t in tools or []}
    if "team_add" not in names or getattr(chat, "parent_chat_id", None):
        return "", ""
    from lembas.services import subagents as subagents_rules

    low, high = setting(db, chat)
    owner = db.get(User, chat.user_id)
    own = bool(owner is not None and subagents_rules.own_note(db, owner, chat))
    return rules.size_block(low, high, own), rules.size_state(low, high, own)


def take_stopped(db, chat: Chat, *, persist: bool) -> list[str]:
    """The names the person stopped that the lead has not been told, taken."""
    row = _team_row(db, chat.id)
    if row is None:
        return []
    names = list((row.data_json or {}).get("stopped_unsaid") or [])
    if names and persist:
        row.data_json = {**(row.data_json or {}), "stopped_unsaid": []}
    return names


# --- What the UI and the API read -----------------------------------------------------
def snapshot(db, lead_id: str, since: int = 0) -> dict[str, Any] | None:
    """The team as the Team panel and `/api/v2` show it: the tree and the room
    since `since` -- everything, for the person sees the whole room."""
    team = load(db, lead_id)
    if team is None:
        return None
    rows = {r.name: r for r in _member_rows(db, lead_id)}
    tree = []
    for agent, depth in team.tree():
        row = rows.get(agent.name)
        tree.append(
            {
                "name": agent.name,
                "manager": agent.manager,
                "role": agent.role,
                "state": agent.state,
                "model": agent.model,
                "agent": agent.agent if agent.name != rules.LEAD else "",
                "lead": agent.may_lead or agent.name == rules.LEAD,
                "depth": depth,
                "chat_id": row.chat_id if row is not None else lead_id,
            }
        )
    room = [
        {
            "n": p.n,
            "from": p.sender,
            "to": list(p.to),
            "text": p.text,
            "report": p.report,
            "created": datetime.fromtimestamp(p.created, UTC).isoformat() if p.created else "",
        }
        for p in team.room
        if p.n > since
    ]
    low, high = setting(db, db.get(Chat, lead_id))
    return {
        "offered": team.offered,
        "min": low,
        "max": high,
        "size": team.size(),
        "parallel": team.slots(),
        "goal": team.goal,
        "agents": tree,
        "room": room,
        "cursor": team.room[-1].n if team.room else 0,
        "version": version(lead_id),
    }


def strip_rows(db, lead_id: str) -> list[dict[str, Any]]:
    """Members working or waiting, as the job strip shows them (§11's
    `description` being `<name>: <role>`)."""
    rows = []
    for member in _member_rows(db, lead_id):
        if member.state not in (rules.WORKING, rules.WAITING):
            continue
        started = member.run_started or member.created_at
        seconds = 0
        if started is not None:
            seconds = max(0, int(time.time() - (_epoch(started) or time.time())))
        rows.append(
            {
                "id": member.name,
                "kind": "team",
                "state": "running",
                "team_state": member.state,
                "description": f"{member.name}: {member.role}",
                "agent": member.agent,
                "model": member.model,
                "seconds": seconds,
                "command": "",
            }
        )
    return rows


def has_team(db, lead_id: str) -> bool:
    return _team_row(db, lead_id) is not None


# --- Deleting -------------------------------------------------------------------------
def forget_for_chats(db, chat_ids: list[str]) -> list[Chat]:
    """Deleting a lead chat stops its whole team (§4): every member's turn is
    stopped, the rows go, and the members' hidden chats are returned for the
    caller to delete with it. Does not commit."""
    from lembas.services import generation as generation_service

    if not chat_ids:
        return []
    members = list(db.scalars(select(TeamAgent).where(TeamAgent.lead_chat_id.in_(chat_ids))))
    chats: list[Chat] = []
    for member in members:
        if member.chat_id:
            running = generation_service.running_for(member.chat_id)
            if running is not None:
                generation_service.request_stop(running.message_id)
            child = db.get(Chat, member.chat_id)
            if child is not None and child.id not in chat_ids:
                chats.append(child)
        db.delete(member)
    for row in db.scalars(select(TeamMessage).where(TeamMessage.lead_chat_id.in_(chat_ids))):
        db.delete(row)
    for row in db.scalars(select(TeamRow).where(TeamRow.lead_chat_id.in_(chat_ids))):
        db.delete(row)
    for lead_id in chat_ids:
        task = _SUPERVISORS.pop(lead_id, None)
        if task is not None:
            with contextlib.suppress(Exception):
                task.cancel()
    return chats


__all__ = [
    "cap",
    "clear",
    "defs_for",
    "ensure_supervisor",
    "forget_for_chats",
    "has_team",
    "load",
    "member_any",
    "member_row",
    "model_parallel",
    "note_block",
    "offered",
    "operate",
    "person_stop",
    "refusal_for_call",
    "setting",
    "snapshot",
    "strip_rows",
    "take_stopped",
    "task_refusal",
    "tool_defs",
    "user_default",
    "version",
    "whoami",
]
