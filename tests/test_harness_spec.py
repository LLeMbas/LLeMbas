"""The harness spec shared with the LLeMbas CLI, run through LLeMbas.

`src/lembas/harness_spec/` is vendored from the CLI (`scripts/fetch_harness.py`)
and must match its lock. Every conformance case of an area LLeMbas implements is
run here; the CLI runs the same files. A case failing on one side only is a
difference between the two harnesses -- the thing the spec exists to prevent.

An area LLeMbas does not implement yet is skipped *by name* with the reason, so
the gap is visible in every test run rather than forgotten.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

from lembas.services import chat as chat_service
from lembas.services import (
    device_link,
    generation,
    harness_spec,
    jobs,
    phone,
    plans,
    prompts,
    reasoning,
    team,
)
from lembas.services import tools as tools_service
from lembas.services.agent import policy, shell
from lembas.services.llm import openai_client
from lembas.services.schedule import notify
from lembas.services.schedule import runs as schedule_runs

ROOT = Path(__file__).resolve().parent.parent

AREAS = {
    "rules": lambda c: _rules(c),
    "hardline": lambda c: r.id
    if (r := shell.hardline_command(c["line"], branch=c.get("branch")))
    else None,
    "split": lambda c: (lambda s: {"commands": s.commands, "unsafe": s.unsafe})(
        shell.split_command(c["line"])
    ),
    "plain": lambda c: shell.plain_commands(c["line"]),
    "arity": lambda c: " ".join(shell.prefix(shell.words(c["command"]))),
    "always": lambda c: policy.always_patterns("bash", c["line"]),
    "think": lambda c: _think(c),
    "effort": lambda c: {
        "refused": generation._effort_was_refused(c["message"]),
        "advertised": generation._advertised_efforts(c["message"]),
    },
    "plan": lambda c: _plan(c),
    "toolcall_index": lambda c: _toolcalls(c),
    "fill": lambda c: _fill(c),
    "narrow": lambda c: _narrow(c),
    "memory": lambda c: _memory(c),
    # The note a session is given about a job (spec 2.0.0): pure, from the
    # job's record. `services/jobs.py note`.
    "jobs": lambda c: jobs.note(c),
    # Teams (spec 3.2.0): the rules, step by step, on `services/team.py`'s
    # model of one lead session's team -- the same functions the chat's team
    # (`services/team_run.py`) applies to its rows.
    "team": lambda c: _team(c),
    "progress": lambda c: _progress(c),
    # Spec 3.7.0: one display in every client (`services/display.py`), and
    # the three sentences a `python` call answers when it could not run.
    "display": lambda c: _display(c),
    "python": lambda c: {"text": _python_text(c)},
    # Spec 3.8.0: what a schedule's run leaves (`services/reports.py`), and
    # HTML pages in answers as text (`services/html_pages.py`).
    "reports": lambda c: _reports(c),
    "pages": lambda c: _pages(c),
    # Spec 3.5.0: what a device makes of a scheduled turn (the server says it
    # in the schedule's form), the `[SILENT]` rule its runs share with the
    # device's, and the watch command's hash (the judge cases are the device's).
    "scheduled": lambda c: _scheduled(c),
    # Spec 3.10.0: what is done with an incomplete row after a restart or a
    # dropped link, from what the device's status says -- and a turn the
    # harness started is never sent (`device_link.reattach_decision`, the one
    # place `_reattach` decides).
    "reattach": lambda c: _reattach(c),
    # Spec 3.10.0 (`session/cancel` with a turn id): what this instance may
    # expect of a device with `harness_turns` -- `device_link.cancel_effect`.
    "cancel": lambda c: device_link.cancel_effect(
        str(c.get("turn") or ""), str(c.get("running") or ""), list(c.get("queued") or [])
    ),
    # Spec 3.10.0, as amended (acp.md, *A session that still has work out*,
    # *The run waits for its subagents*): what a session still has out, and
    # whether a schedule's run waits for it -- `schedule/runs.py outstanding`,
    # which is where this instance's own scheduled runs with a team end
    # (`schedule/runner.py follow`).
    "outstanding": lambda c: schedule_runs.outstanding(c.get("agents") or [], c.get("jobs") or []),
    "silent": lambda c: {
        "silent": notify.is_silent(c["text"]), "stripped": notify.strip_sentinel(c["text"])
    },
    "monitor": lambda c: _monitor(c),
    # Spec 3.11.0. Each runs the part this server answers and skips, by its
    # reason, the part that is the device's alone (`_editor`, `_show`,
    # `_device_files`).
    "editor": lambda c: _editor(c),
    "show": lambda c: _show(c),
    "device_files": lambda c: _device_files(c),
    # Spec 3.9.0: the model a new agent chat on a device and directory, or a
    # schedule's run there, starts on (`services/directories.py start`). The
    # `start` and `record` kinds are the device's own.
    "last_model": lambda c: _last_model(c),
    # Spec 3.9.0 (interactive.md): the twin, where a background call goes and
    # scheduled work on an interactive-only model -- `services/interactive.py`,
    # the functions its rows are judged by.
    "interactive": lambda c: _interactive(c),
    # Spec 3.6.0: a phone_action call checked, and the phone's answer as the
    # text the model is told (`services/phone.py`).
    "phone": lambda c: (
        (lambda ok, refused: {"action": ok} if ok else {"refused": refused})(
            *phone.check(c["args"])
        )
        if c["kind"] == "check"
        else phone.result_text(c["status"], c["message"])
    ),
    "delegation": lambda c: _delegation(c),
    # The effort levels a chat offers and what each sends (spec 3.2.0): pure,
    # from the model's metadata. `services/chat.py levels`, `level_fields`.
    "levels": lambda c: _levels(c),
    # What a request sends back of the model's reasoning (spec 3.2.0,
    # context.md §8). `services/chat.py reasoning_back`; the tool loop's own
    # turns carry it through `tools.assistant_turn`.
    "reasoning": lambda c: chat_service.reasoning_back(c["messages"]),
    # Which model a subagent runs on, and when subagents are offered (spec
    # 3.3.0, subagents.md): pure, from the models and what the person said.
    # `services/subagents.py`.
    "subagents": lambda c: _subagents(c),
}


def _seat(served: str, model: dict):
    from lembas.services import subagents

    capacity = model.get("capacity") or {}
    parallel = capacity.get("parallel")
    if parallel is None and capacity.get("single_session"):
        parallel = 1
    return subagents.Seat(
        key=served,
        names=(model["id"], served, model.get("name") or ""),
        parallel=parallel,
        group=capacity.get("group"),
    )


def _subagents(c):
    from lembas.services import subagents

    seats = {served: _seat(served, m) for served, m in c["models"].items()}
    session = seats[c["session"]]
    if c["op"] == "offer":
        offered = bool(c.get("subagents", True)) and subagents.could_serve(
            session, seats.values()
        )
        own = session.serves_two
        return {
            "offered": offered,
            "own": own,
            "note": subagents.note_own() if offered and not own else None,
        }
    target = seats[c["model"]] if c.get("model") else None
    if target is not None and target.key == session.key:
        target = None
    # Only the person's words: `other` (the model's, a tool's) is never read.
    named = target is not None and subagents.named_in(c.get("said") or [], target.names)
    refused = subagents.refusal(session, target, named=named)
    if refused:
        return {"refused": refused}
    return {"model": (target or session).key}


def _team(c):
    start = c["start"]
    capacity = start.get("capacity") or {}
    offered = bool(start.get("subagents", True)) and team.capacity_allows(
        capacity.get("parallel"), bool(capacity.get("single_session"))
    )
    state = team.Team(
        min=start["min"],
        max=start["max"],
        offered=offered,
        parallel=capacity.get("parallel"),
        single_session=bool(capacity.get("single_session")),
        steps_main=200,
        steps_sub=50,
    )
    state.lead.model = "m"
    state.lead.mode = start.get("mode") or "edit"
    out = []
    for step in c["steps"]:
        op = step["op"]
        by = step.get("by", team.LEAD)
        if op == "offered":
            out.append({"tools": team.offered_tools(state, by), "setting": state.offered})
        elif op == "call":
            tool, args = step["tool"], step.get("args") or {}
            delivered: dict = {}
            if tool == "team_add":
                result = team.add(state, by, args).text
            elif tool == "team_assign":
                result, delivered = team.assign(state, by, args)
            elif tool == "team_replace":
                result = team.replace(state, by, args).text
            elif tool in ("team_finish", "team_whoami", "team_findings", "team_request") and (
                refused := team.unmet(state, by)
            ):
                result = refused
            elif tool == "team_finish":
                result, delivered = team.finish_task(state, by, args.get("report", ""))
            elif tool == "team_whoami":
                result = team.whoami(state, by)
            elif tool == "team_findings":
                if args.get("action") == "write":
                    result = team.note_finding(state, by, args.get("text", ""))
                else:
                    result = team.read_findings(state, by, args.get("of") or "")
            elif tool == "team_request":
                risk = str((harness_spec.tools().get(args.get("tool")) or {}).get("risk") or "")
                result, delivered = team.request(state, by, args, risk)
            elif tool == "team_decide":
                result, delivered = team.decide(state, by, args)
            elif tool == "team_send":
                result, delivered = team.send(state, by, args.get("to"), args.get("message"))
            elif tool == "team_stop":
                result, _names = team.stop(state, by, args.get("name"))
            elif tool == "team_read":
                refused = team.unmet(state, by)
                assert not refused, refused
                _text, shown = team.read_text(state, by, int(args.get("since") or 0))
                out.append(
                    {
                        "room": [{"n": p.n, "from": p.sender, "to": p.addressed()} for p in shown],
                        "delivered": {},
                    }
                )
                continue
            elif tool == "task":
                result = team.task_refusal(state, by) or None
                if result is None and state.offered:
                    team.task_started(state, by)
            else:
                result = team.manager_refusal(state, by, tool, args=args) or None
            out.append({"result": result, "delivered": delivered})
        elif op == "finish":
            delivered = team.finish(state, by, step.get("reply", ""), step.get("reason", "stop"))
            out.append({"delivered": delivered})
        elif op == "set":
            if "min" in step:
                state.min = step["min"]
            if "max" in step:
                state.max = step["max"]
            if "capacity" in step:
                state.parallel = step["capacity"].get("parallel")
                state.single_session = bool(step["capacity"].get("single_session"))
            out.append(None)
        elif op == "person_stop":
            team.person_stop(state, step["name"])
            out.append(None)
        elif op == "user":
            team.person_message(state)
            out.append({"note": team.wrap_note(team.note_blocks(state))})
        elif op == "state":
            out.append(team.state_rows(state))
        elif op == "task_done":
            team.task_done(state, by)
            out.append(None)
        elif op == "context":
            team.set_context(state, by, step["used"], step["window"])
            out.append(None)
        elif op == "context_full":
            text = team.pause(state, by)
            out.append({"delivered": {by: [text]} if text else {}})
        elif op == "started":
            out.append({"text": state.started.get(by)})
        elif op == "tree":
            info = team.tree_info(state)
            keys = ("id", "name", "parent", "state", "mode", "request")
            out.append(
                {
                    "size": info["size"],
                    "open_slots": info["open_slots"],
                    "agents": [{k: a[k] for k in keys} for a in info["agents"]],
                    "ended": [{k: a[k] for k in ("id", "name", "state")} for a in info["ended"]],
                }
            )
        elif op == "main_mode":
            team.set_main_mode(state, step["mode"])
            out.append(None)
        else:
            raise AssertionError(f"unknown team op {op!r}")
        state.effects.clear()
    return out



def _progress(c):
    from lembas.services import progress

    given, now = c["progress"], c["now"]
    return {"text": progress.text(given, now), "line": progress.line(given, now)}


def _spec_evaluate(call: dict, mode: str, grants: list[dict]) -> tuple[str, str]:
    """`delegation.json`'s `call`: the spec's default rules and modes, with the
    grants -- `team.spec_evaluate`, what a subagent's call is judged by."""
    tool = call["tool"]
    risk = {"read": "read", "bash": "execute"}.get(tool, "write")
    subject = call["line"] if tool == "bash" else call["path"]
    return team.spec_evaluate(tool, risk, subject, mode, grants)


def _delegation(c):
    op = c["op"]
    if op == "add":
        checked = team.check_mode(c["parent_mode"], c.get("mode"), c.get("request"))
        if isinstance(checked, str):
            return {"result": checked, "mode": None}
        return {"result": None, "mode": checked[0]}
    if op == "call":
        call = c["call"]
        verdict = team.who_decides(
            lambda mode, grants: _spec_evaluate(call, mode, grants),
            mode=c["mode"],
            main=c["main_mode"],
            risk={"read": "read", "bash": "execute"}.get(call["tool"], "write"),
            request=c.get("request") or [],
            grants=c.get("grants") or [],
            unattended=bool(c.get("unattended")),
        )
        if verdict.answer == "refused" and not c.get("own_reason"):
            return {"answer": verdict.answer, "text": verdict.text}
        return {"answer": verdict.answer}
    if op == "request":
        state = team.Team(min=1, max=4)
        state.goal = "g"
        state.lead.mode = "auto"
        state.agents.append(team.Agent("sub", manager=team.LEAD, id="s1", mode="manual",
                                       request=list(c["request"])))
        risk = str((harness_spec.tools().get(c["tool"]) or {}).get("risk") or "")
        result, _ = team.request(state, "sub", {"tool": c["tool"], "pattern": "*", "why": "w"},
                                 risk)
        return {"result": result}
    if op == "switch":
        return team.tighten(c["main_to"], c["agents"])
    raise AssertionError(f"unknown delegation op {op!r}")


def _levels(c):
    model = c["model"]
    if c["op"] == "levels":
        offered = chat_service.levels(bool(model.get("thinking_switch")), model["efforts"])
        return {
            "levels": offered,
            "control": chat_service.control(offered),
            "start": chat_service.start_level(offered, model["efforts"], model.get("effort")),
        }
    if c["op"] == "request":
        return chat_service.level_fields(
            c["level"],
            thinking_switch=bool(model.get("thinking_switch")),
            efforts=model["efforts"],
            effort=model.get("effort"),
            effort_style=model.get("effort_style", chat_service.STYLE_BOTH),
        )
    raise AssertionError(f"unknown levels op {c['op']!r}")


def _fill(c):
    try:
        return {"text": harness_spec.fill(c["text"], c["vars"])}
    except KeyError:
        names = harness_spec.VARIABLE.findall(c["text"])
        return {"missing": sorted({name for name in names if name not in c["vars"]})}


def _narrow(c):
    try:
        return {"parameters": harness_spec.narrow(c["parameters"], c["narrow"])}
    except harness_spec.NarrowError as exc:
        return {"error": exc.code}


def _memory(c):
    from lembas.services import memories

    r = memories.apply_ops(c["target"], c["entries"], c["ops"], c["limit"])
    return {
        "ok": r["ok"],
        "entries": r["after"] if r["ok"] else c["entries"],
        "message": r["message"],
        "usage": r["usage"],
        "shown": "entries" in r,
    }


def _toolcalls(c):
    """The spec writes a delta flat; the wire puts name and arguments under `function`."""
    acc = openai_client.ToolCallAccumulator()
    for delta in c["deltas"]:
        fragment = {k: delta[k] for k in ("index", "id") if k in delta}
        function = {k: delta[k] for k in ("name", "arguments") if k in delta}
        if function:
            fragment["function"] = function
        acc.feed([fragment])
    return acc.calls


def _plan(c):
    if c["op"] == "normalise":
        return plans.normalise(c["plan"])
    if c["op"] == "update":
        return plans.apply(c["plan"], c["changes"])
    if c["op"] == "todos":
        return plans.from_todos(c["todos"])
    raise AssertionError(f"unknown plan op {c['op']!r}")


def _think(c):
    splitter = reasoning.ReasoningSplitter()
    out = {"reasoning": "", "text": ""}
    pieces = [p for chunk in c["chunks"] for p in splitter.feed(chunk)] + list(splitter.flush())
    for kind, text in pieces:
        out["reasoning" if kind == "reasoning" else "text"] += text
    return out


# The patch tools are not LLeMbas's: an agent chat runs on a linked LLeMbas CLI,
# which applies patches and runs these cases itself. `edit` is run here now, in
# tests/test_chat_files.py, against the chat's own edit tool.
_ON_THE_DEVICE = "the patch tools run on the linked LLeMbas CLI, not in LLeMbas"

def _scheduled(case: dict) -> dict:
    from lembas.services.schedule import device

    return device.effective(
        accept=case["accept"], mode=case.get("mode"), max_mode=case["max_mode"],
        approval_wait_s=case.get("approval_wait_s"),
    )


def _last_model(c):
    from lembas.services import directories

    if c["kind"] != "client":
        pytest.skip(f"last_model {c['kind']}: {_ON_THE_DEVICE}")
    return directories.start(
        named=c.get("named"), directory=c.get("directory"), has=list(c["has"]),
        default=c.get("default"), scheduled=bool(c.get("scheduled")),
        interactive_only=list(c.get("interactive_only") or []),
    )


def _interactive(c):
    from lembas.services import interactive

    if c["kind"] == "twin":
        return interactive.twin_id(c["model"], c["models"])
    if c["kind"] == "background":
        return interactive.background_call(
            c["call"], c["model"], c["models"], c["defaults"], c.get("unfit") or []
        )
    return interactive.scheduled_run(c["model"], c["models"])


def test_the_interactive_sentences_are_the_specs_word_for_word():
    """What a person reads here and what a device says are one sentence: the
    server's (translated where shown) and `loop.json` `interactive.texts`."""
    from lembas.services import interactive

    rules = harness_spec.loop()["interactive"]
    assert rules["field"] == rules["reason"] == "interactive_only"
    assert interactive.SCHEDULED_REFUSED.replace("%(model)s", "{{model}}") == (
        rules["texts"]["scheduled"]
    )
    assert rules["texts"]["compact"] == interactive.COMPACT_REFUSED
    assert rules["background"] == {
        "title": "skip", "compaction": "refuse", "auto_compaction": "skip"
    }


def _monitor(case: dict):
    from lembas.services.schedule import device

    if case["kind"] != "hash":
        pytest.skip("the watch command is judged on the device, by its permission rules")
    return device.monitor_hash(case["output"].encode("utf-8"), case["exit"])


# --- Spec 3.11.0: an editor as the client, files shown, device files -----------------------
# What of `editor.json` is the device's alone, by `kind`, and why.
_EDITOR_ON_THE_DEVICE = {
    "trim": "`_lembas/complete` is the CLI's method: it cuts a long prefix or suffix before "
    "it asks this server, whose own answer to one past the cap is a 413 in words "
    "(tests/test_complete.py)",
    "message": "`_lembas/edit` is the CLI's method: the rewrite's message is made on the "
    "device, and this server only serves the model request it turns into",
    "output": "`_lembas/edit` is the CLI's method: what a rewrite answers is made on the device",
    "model": "`_lembas/edit` is the CLI's method: the device chooses the rewrite's model from "
    "what this server tells it (`/v1/lembas/editor`, tests/test_editor_settings.py)",
    "diff": "what an approval's content is made of is the device's choice; this server reads "
    "the diff items it is sent (`interaction.diffs_of`, tests/test_editor_context.py)",
    "buffer": "unsaved text is an editor's on the same machine (`serve --stdio`): the link's "
    "client holds no buffer and says no ACP `fs`",
}


def _editor(c: dict) -> dict:
    """`editor.json`: the block a message's editor context becomes, which a
    chat on this server says to its model itself."""
    from lembas.services import editor_context

    if c["kind"] != "context":
        pytest.skip(f"editor/{c['kind']}: {_EDITOR_ON_THE_DEVICE[c['kind']]}")
    return {"block": editor_context.block(c["editor"], c["root"], c.get("limits"))}


def _show(c: dict) -> dict:
    """`show.json` as this server's own `show` tool decides for a file of the
    tree: a text file's kind and language by its name, and the two limits."""
    from lembas.services.media import shown as shown_media
    from lembas.services.tools import files as file_tools

    if not c["text"]:
        if not c["media"]:
            pytest.skip(
                "show: a client without `media` is the device's to refuse; this server "
                "always shows a file that is not text"
            )
        if c["size"] > shown_media.limits()["max_bytes"]:
            return {"refused": "too_large"}
        pytest.skip(
            "show: the kind and type a device reads off a name are its hint; this server "
            "reads both from the bytes (tests/test_show_media.py)"
        )
    if c["size"] > file_tools.SHOW_MAX_BYTES:
        return {"refused": "too_large"}
    kind, language = file_tools.show_kind(c["name"])
    name = c["name"].rsplit(".", 1)[-1].lower()
    if c["media"] and name in ("csv", "tsv", "svg", "ipynb", "png"):
        pytest.skip(
            "show: `table`, `svg` and `notebook` (and a name that promises a picture) are "
            "what a device tells a client; this server's own card keeps the four text kinds "
            "and its viewer picks the view from the file's bytes (tests/test_file_viewers*)"
        )
    return {"kind": kind, "via": "text", **({"language": language} if language else {})}


def _device_files(c: dict) -> dict:
    """`device_files.json`: the device judges every path. What this server
    computes beforehand, as advice to a client, is whether a path is one of
    the files that run code -- as far as the path alone says."""
    from lembas.services import device_files

    if c["kind"] == "base":
        pytest.skip(
            "device_files/base: the device compares the base where it writes; this server "
            "passes `base` and `overwrite` on as sent (test_a_base_is_passed_on_as_sent)"
        )
    if c["kind"] == "again":
        pytest.skip("device_files/again: judged again on the device, after its own waits")
    if "home" not in c:
        pytest.skip(
            "device_files/path: roots, links, the CLI's own files, protected paths and the "
            "read-only mode are the device's to judge; this server passes its refusal on "
            "(tests/test_device_files.py)"
        )
    home = c["home"].rstrip("/")
    if c.get("links") or c["path"].startswith(f"{home}/."):
        pytest.skip(
            "device_files/path: where a link really leads, and the start-up files under the "
            "device user's home, are known on the device only; its refusal is passed on"
        )
    if c["op"] != "read" and not c.get("files_that_run_code") and device_files.runs_code(
        c["path"]
    ):
        return {"refused": "runs_code"}
    return {"ok": True, "real": c["path"]}


def test_a_base_is_passed_on_as_sent():
    """`device_files.json`, `kind: base`: the device decides, so what a client
    said of its base must reach it unchanged -- absent stays absent, null
    stays null, a hash stays that hash, and `overwrite` is said when it was."""
    from lembas.api.v2.device_files import how

    cases = [
        c for c in json.loads(
            (harness_spec.conformance_dir() / "device_files.json").read_text(encoding="utf-8")
        )["cases"] if c["kind"] == "base"
    ]
    assert len(cases) >= 9
    for case in cases:
        body = {key: case[key] for key in ("base", "overwrite") if key in case}
        sent = how(body)
        if case.get("overwrite"):
            # Said outright: the device writes whatever is there.
            assert sent == {"overwrite": True}, case
        elif "base" in case:
            assert sent == {"base": case["base"]}, case
        else:
            assert sent == {}, case


def test_the_numbers_of_spec_3_11_are_the_vendored_specs():
    """The limits are read from the vendored spec; each module's own number
    is only what it falls back to, and is held to the spec here."""
    from lembas.api.v1 import lembas as complete_api
    from lembas.services import device_files, editor_context, interaction
    from lembas.services.media import shown as shown_media
    from lembas.services.tools import files as file_tools

    loop = harness_spec.loop()
    files, editor = loop["files"], loop["editor"]
    assert shown_media.limits() == {
        "max_bytes": files["show"]["media_max_bytes"],
        "chunk_bytes": files["chunk_max_bytes"],
        "wait_seconds": files["show"]["media_wait_seconds"],
    }
    assert (
        files["show"]["media_max_bytes"], files["chunk_max_bytes"],
        files["show"]["media_wait_seconds"],
    ) == (shown_media.MAX_BYTES, shown_media.CHUNK_BYTES, shown_media.WAIT_SECONDS)
    assert files["show"]["text_max_bytes"] == file_tools.SHOW_MAX_BYTES
    assert device_files._chunk() == files["chunk_max_bytes"]
    assert files["upload_max_bytes"] >= device_files.WRITE_MAX_BYTES
    assert files["list_max"] == device_files.MAX_ENTRIES
    rules = files["runs_code"]
    assert device_files._runs_code_rules() == rules
    assert {key: rules[key] for key in device_files.RUNS_CODE} == device_files.RUNS_CODE
    assert editor_context.limits() == editor["context"]
    assert editor["context"] == editor_context.LIMITS
    assert editor["complete"]["max_bytes"] == complete_api.MAX_SIDE_BYTES
    assert editor["complete"]["max_tokens_default"] == complete_api.DEFAULT_TOKENS
    assert editor["complete"]["max_tokens_cap"] == complete_api.MAX_TOKENS
    assert editor["diff"]["max_bytes"] == interaction.MAX_DIFF_CHARS


def test_the_show_tool_says_what_the_spec_says_and_still_registers():
    """The tool's description is the vendored spec's, which from 3.11.0 says a
    file that is not text is shown in the conversation."""
    from lembas.services.tools import files as file_tools

    spec = harness_spec.tools()["show"]
    assert "whether or not you can read that kind of file" in spec["description"]
    assert spec["requires"] == ["display"] and file_tools.show_unavailable() == spec["unavailable"]
    assert "show" in SHARED_ADOPTED


def _display(c: dict) -> dict:
    from lembas.services import display

    show = c["show"]
    if show == "title":
        return {"title": display.title(c["args"]) or None}
    if show == "duration":
        return {"duration": display.duration(c.get("ms"), c["state"]) or None}
    if show == "change":
        added, removed = display.change(c["diff"])
        return {"added": added, "removed": removed, "text": display.change_text(added, removed)}
    if show == "facts":
        return {"facts": display.facts(
            c.get("block", ""), diff=c.get("diff", ""), exit_code=c.get("exit"),
            hits=c.get("hits"),
        )}
    if show == "end":
        return {"line": display.end_line(c.get("progress")) or None}
    if show == "drawn":
        return {"drawn": display.drawn(c.get("block"))}
    raise AssertionError(f"display: unknown case {show!r}")


def _reports(c: dict) -> dict:
    from lembas.services import reports

    show = c["show"]
    if show == "offered":
        state = reports.tool_state(
            session=c["session"], notify=c.get("notify"), turn=c.get("turn", "run"),
            subagent=bool(c.get("subagent")),
        )
        if state == "unavailable":
            return {"tool": state, "text": harness_spec.tools()["report_write"]["unavailable"]}
        return {"tool": state}
    if show == "instruction":
        return {"text": reports.instruction(c.get("notify"), c.get("condition"))}
    if show == "result":
        return {"text": reports.result_text(int(c["calls"]))}
    if show == "run":
        report, note = reports.outcome(
            notify=c.get("notify"), title=c.get("title", ""), calls=c.get("calls") or [],
            answer=c.get("answer", ""),
        )
        return {"report": report, "note": note}
    raise AssertionError(f"reports: unknown case {show!r}")


def _pages(c: dict) -> dict:
    from lembas.services import html_pages

    show = c["show"]
    if show == "fence":
        pages, projection = html_pages.fence(c["text"])
        return {"pages": [{"title": p.title, "html": p.html} for p in pages],
                "projection": projection}
    if show == "note":
        return {"note": html_pages.note(c["title"])}
    if show == "offered":
        return {"offered": html_pages.offered(
            instance=bool(c.get("instance")), model=bool(c.get("model")),
            chat=bool(c.get("chat")), where=c.get("where", ""),
        )}
    if show == "note_line":
        return {"line": html_pages_note_line(c)}
    if show == "static":
        why = html_pages.static_faults(c["html"])
        return {"static": False, "why": why} if why else {"static": True}
    raise AssertionError(f"pages: unknown case {show!r}")


def html_pages_note_line(c: dict) -> str:
    from lembas.services import prefix

    return prefix.pages_line(c["change"], c.get("pages_text", ""))


def _python_text(c: dict) -> str:
    from lembas.services.tools import files as file_tools

    if c["situation"] == "no_page":
        return file_tools.python_unavailable()
    if "seconds" in c:
        assert c["seconds"] == file_tools.PYTHON_SECONDS
    return file_tools.python_text(c["situation"])


def _rules(c):
    """permission/rules.md: which rule decides, and what making one does."""
    from lembas.services.agent import rules

    if "call" in c:
        pytest.skip(
            "rules/call: an \"always\" answer to a file call, and the external_directory rule "
            "it makes, belong to a session that asks the person about its own file tools -- the "
            "CLI's; the server's chat tools are never put to the person, and a device's "
            "approvals and the rules they make are the device's"
        )
    read = rules.defaults() if c.get("defaults") else []
    read += rules.from_config(c.get("user"), rules.LAYER_USER)
    read += rules.from_config(c.get("project"), rules.LAYER_PROJECT)
    read += [
        rules.Rule(m["permission"], m["pattern"], m["action"], rules.LAYER_MADE, m["by"])
        for m in c.get("made") or []
    ]
    if "set" in c:
        new = c["set"]
        return rules.judge(
            rules.Rule(new["permission"], new["pattern"], new["action"], rules.LAYER_MADE,
                       rules.BY_MENU),
            read,
        )
    return rules.action(c["request"]["permission"], c["request"]["pattern"], read)


# Areas of the spec LLeMbas does not run yet, or no longer runs, and why.
PENDING = {
    "permission": "LLeMbas's modes are still its own table (agent/policy.py POLICY); the spec's "
    "modes.json and default rules are adopted later -- see the LLeMbas CLI's harness-parity notes",
    "edit": "run in tests/test_chat_files.py against the chat's edit tool",
    "chunk": "the character splitter was the 1.x library's; the server's index cuts by tokens "
    "(chunk_tokens, run in tests/test_index.py)",
    "library_scope": "knowledge bases are gone from the server (spec 3.0.0); the CLI keeps its "
    "local library",
    "chunk_tokens": "run in tests/test_index.py",
    "context": "run in tests/test_context.py",
    "prefix": "the CLI's cases drive its engine (session steps, MCP waits); the server's chat "
    "keeps the same rules in tests/test_prefix.py, test_compaction.py and test_plans.py",
    "fs_access": "run in tests/test_fs_access.py",
    "instructions": "run in tests/test_workspace.py",
    "terminal": "spec 3.12.0, a terminal as the client: offered by the CLI inside a LLeMbas "
    "terminal only -- the server never offers terminal_run or terminal_read",
    "limits": "spec 3.15.0, the device's limits judged on every request of an open session: "
    "the device's alone (acp.md, *The device's limits*) -- the server never sets or widens "
    "them; it passes the device's refusal on (tests/test_device_link.py)",
    "address": "LLeMbas connection 1: the rule is for what connects to a server (CLI, Desktop, "
    "Android, the editors); the server types no address of its own",
    "version": "LLeMbas connection 1: judged by the connecting side; the server's share "
    "(min_clients in discovery, the link's protocols) is run in tests/test_device_link.py",
    "errors": "LLeMbas connection 1: the sentences a client says; the server's share (close "
    "codes, the token challenge, Retry-After) is run in tests/test_device_link.py",
    "unidiff": _ON_THE_DEVICE,
    "envelope": _ON_THE_DEVICE,
    "paths": "a chat's paths are the server's tree's (`/home/<name>`), not a device's project "
    "root: the environment lines and relative-to-root resolution are the CLI's (context.md §11)",
}


def _cases():
    for path in sorted(harness_spec.conformance_dir().glob("*.json")):
        area = path.stem
        doc = json.loads(path.read_text(encoding="utf-8"))
        for n, case in enumerate(doc["cases"]):
            yield pytest.param(area, case, id=f"{area}-{n}")


def _semver(text: str) -> tuple[int, ...]:
    return tuple(int(part) for part in text.strip().lstrip("v").split("."))


def test_the_vendored_spec_matches_its_lock():
    """The lock is what makes the vendored copy a *pinned* one.

    Skipped, not failed, while the spec directory carries a newer version than
    the lock: that is the state between copying the CLI's `harness/` over for
    development and `fetch_harness.py --update vX.Y.Z` re-pinning it at
    release. Older than the lock, or the same version with other bytes, is an
    edit by hand and fails.
    """
    lock = json.loads((ROOT / "scripts" / "harness.lock.json").read_text())
    if _semver(harness_spec.version()) > _semver(lock["version"]):
        pytest.skip(
            f"the spec directory is {harness_spec.version()} and the lock pins "
            f"{lock['version']}: a development copy, re-pinned at release with "
            "scripts/fetch_harness.py --update"
        )
    r = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "fetch_harness.py")], capture_output=True, text=True
    )
    assert r.returncode == 0, r.stdout + r.stderr


def _reattach(case):
    return {
        "do": device_link.reattach_decision(
            str(case["turn"]), dict(case["status"]), machine=case.get("machine") is True
        )
    }


def test_the_reattach_cases_are_in_the_vendored_spec():
    """`conformance/reattach.json` is new in spec 3.10.0. The runner for it is
    here already (`AREAS["reattach"]`); the cases run by themselves, as
    `test_conformance[reattach-N]`, from the moment the vendored copy has the
    file. Until then this says so in every run, rather than nothing saying it.
    (tests/test_device_spec310.py states the same table in this project's own
    words meanwhile.)"""
    path = harness_spec.conformance_dir() / "reattach.json"
    if not path.exists():
        pytest.skip(
            f"reattach: the vendored spec is {harness_spec.version()} and has no "
            "conformance/reattach.json -- it arrives with spec 3.10.0: "
            "python scripts/fetch_harness.py --update <the CLI tag that carries 3.10.0>"
        )
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    assert cases, "reattach.json has no cases"
    assert {c["expect"]["do"] for c in cases} >= {"follow", "wait", "import", "resend"}
    for case in cases:
        given = {k: v for k, v in case.items() if k != "expect"}
        assert _reattach(given) == case["expect"], given


def test_the_cancel_cases_are_in_the_vendored_spec():
    """`conformance/cancel.json` (spec 3.10.0): run as
    `test_conformance[cancel-N]` once the vendored copy has the file; until
    then this says so in every run."""
    path = harness_spec.conformance_dir() / "cancel.json"
    if not path.exists():
        pytest.skip(
            f"cancel: the vendored spec is {harness_spec.version()} and has no "
            "conformance/cancel.json -- it arrives with spec 3.10.0: "
            "python scripts/fetch_harness.py --update <the CLI tag that carries 3.10.0>"
        )
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    assert cases, "cancel.json has no cases"
    for case in cases:
        given = {k: v for k, v in case.items() if k not in ("expect", "about")}
        assert AREAS["cancel"](given) == case["expect"], given


def test_which_turn_a_cancel_touches_in_this_projects_own_words():
    effect = device_link.cancel_effect
    assert effect("", "h2", ["t8"]) == {"cancelled": "running", "stops": "h2"}
    assert effect("", "", []) == {"cancelled": "none"}
    assert effect("t7", "t7", []) == {"cancelled": "running", "stops": "t7"}
    assert effect("t8", "h2", ["t8"]) == {"cancelled": "queued", "withdraws": "t8"}
    assert effect("t9", "h2", ["t8"]) == {"cancelled": "none"}


def test_the_outstanding_cases_are_in_the_vendored_spec():
    """`conformance/outstanding.json` came with the amended spec 3.10.0. Its
    runner is here already (`AREAS["outstanding"]`); the cases run by
    themselves, as `test_conformance[outstanding-N]`, once the vendored copy
    has the file. Until then this says so in every run."""
    path = harness_spec.conformance_dir() / "outstanding.json"
    if not path.exists():
        pytest.skip(
            f"outstanding: the vendored spec is {harness_spec.version()} and has no "
            "conformance/outstanding.json -- it arrives with spec 3.10.0: "
            "python scripts/fetch_harness.py --update <the CLI tag that carries 3.10.0>"
        )
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    assert cases, "outstanding.json has no cases"
    for case in cases:
        given = {k: v for k, v in case.items() if k not in ("expect", "about")}
        assert AREAS["outstanding"](given) == case["expect"], given


def test_what_a_session_still_has_out_in_this_projects_own_words():
    """The rule the file states, until the file is here: subagents that work,
    wait or are paused are out; a waiting main agent is a report on its way;
    a background command is work, and never what a run waits for."""
    out = schedule_runs.outstanding
    idle = {"name": "lead", "state": "idle"}
    assert out([idle, {"name": "api", "state": "finished"}], []) == {
        "subagents": [], "commands": [], "run_waits": False, "has_work": False,
    }
    assert out([idle, {"name": "api", "state": "working"}, {"name": "ui", "state": "paused"},
                {"name": "db", "state": "stopped"}], [])["subagents"] == ["api", "ui"]
    assert out([{"name": "lead", "state": "waiting"}], [])["run_waits"] is True
    command = [{"id": "job1", "kind": "command", "state": "running"}]
    assert out([idle], command) == {
        "subagents": [], "commands": ["job1"], "run_waits": False, "has_work": True,
    }
    task = [{"id": "job2", "kind": "subagent", "state": "running"},
            {"id": "job3", "kind": "subagent", "state": "done"}]
    assert out([idle], task)["subagents"] == ["job2"] and out([idle], task)["run_waits"]


def test_the_reattach_runner_runs_a_file_that_is_there(tmp_path, monkeypatch):
    """Both sides of the test above, on a file made up here: with the file in
    the spec's directory the cases are run and a wrong answer fails; without
    it, the test is skipped and says why."""
    monkeypatch.setattr(harness_spec, "conformance_dir", lambda: tmp_path)
    with pytest.raises(pytest.skip.Exception, match="arrives with spec 3.10.0"):
        test_the_reattach_cases_are_in_the_vendored_spec()

    def case(turn, do, *, machine=False, **status):
        row = {"turn": turn, "status": status, "expect": {"do": do}}
        return {**row, "machine": True} if machine else row

    right = [
        case("a", "follow", turnId="a"),
        case("a", "wait", turnId="b", queued=["a"]),
        case("a", "import", lastTurnId="a"),
        case("a", "resend", lastTurnId="b"),
        case("n", "import", machine=True, lastTurnId="b"),
    ]
    (tmp_path / "reattach.json").write_text(json.dumps({"cases": right}), encoding="utf-8")
    test_the_reattach_cases_are_in_the_vendored_spec()
    wrong = [*right, case("n", "resend", machine=True, lastTurnId="b")]
    (tmp_path / "reattach.json").write_text(json.dumps({"cases": wrong}), encoding="utf-8")
    with pytest.raises(AssertionError):
        test_the_reattach_cases_are_in_the_vendored_spec()


def test_every_area_is_run_or_named_as_pending():
    areas = {p.stem for p in harness_spec.conformance_dir().glob("*.json")}
    assert areas <= set(AREAS) | set(PENDING), sorted(areas - set(AREAS) - set(PENDING))


@pytest.mark.parametrize(("area", "case"), list(_cases()))
def test_conformance(area, case):
    if area in PENDING:
        pytest.skip(f"{area}: {PENDING[area]}")
    if area not in AREAS:
        pytest.skip(f"{area}: not implemented in LLeMbas yet")
    if "expect" not in case:
        # A case the CLI has not recorded yet (`bun run harness record` writes
        # the expected results from its own implementation): run, so a crash
        # shows, but not compared. Skipped by name so the gap is visible.
        AREAS[area](dict(case))
        pytest.skip(f"{area}: the spec has not recorded this case's `expect` yet")
    want = case["expect"]
    given = {k: v for k, v in case.items() if k != "expect"}
    assert AREAS[area](given) == want, given


# --- The tools ----------------------------------------------------------------

# The tools only an agent chat has, offered by the linked LLeMbas CLI under the
# spec's own name, description and parameters. LLeMbas itself offers none of
# them, and the spec scopes them `cli`. (Since spec 3.0.0 the file tools are
# `shared`: a chat has its own over the server's tree.)
DEVICE_TOOLS = (
    "multiedit",
    "apply_patch",
    "bash",
)
# Shared tools LLeMbas offers under the spec's own name, description and
# parameters -- the definition a model is sent is the spec's, read from it.
SHARED_ADOPTED = (
    # Spec 3.8.0: a schedule's run files its report.
    "report_write",
    # The file tools over the chat's tree (spec 3.0.0), and `show` and `recall`.
    "read",
    "write",
    "edit",
    "list",
    "glob",
    "grep",
    "show",
    "recall",
    "plan_write",
    "plan_update",
    "plan_submit",
    "ask_user",
    "task",
    "web_search",
    "web_fetch",
    "memory",
    "skills_list",
    "skill_view",
    "skill_manage",
    # Background jobs (spec 2.0.0), over the hidden chat a helper runs in.
    "job_list",
    "job_output",
    "job_stop",
    "job_send",
    "report",
    # Teams (spec 3.2.0), over the same hidden chats (`services/team_run.py`).
    "team_add",
    "team_send",
    "team_read",
    "team_stop",
    # The tree (spec 3.4.0, subagents.md §8).
    "team_whoami",
    "team_finish",
    "team_findings",
    "team_request",
    "team_decide",
    "team_assign",
    "team_replace",
)
# Shared tools whose LLeMbas implementation keeps its own name or shape for now,
# and why -- the parity page lists the same.
TOOLS_PENDING: dict[str, str] = {
    "session_search": "a chat's own past is searched by the one search box (services/index, "
    "kinds=chat); the tool itself is not offered in a chat yet",
}


def test_every_shared_tool_is_adopted_or_named_as_pending():
    shared = {n for n, t in harness_spec.tools().items() if t["scope"] == "shared"}
    named = set(TOOLS_PENDING) | set(SHARED_ADOPTED)
    assert shared == named, sorted(shared ^ named)
    assert not set(TOOLS_PENDING) & set(SHARED_ADOPTED)


def _registry():
    from lembas.services import subagent, team_run

    book = dict(tools_service.REGISTRY)
    for tool in [
        *subagent.all_tool_defs(),
        *team_run.tool_defs(),
        *team_run.tool_defs(lead=False, request=True),
    ]:
        book.setdefault(tool.name, tool)
    return book


@pytest.mark.parametrize("name", SHARED_ADOPTED)
def test_an_adopted_tool_is_sent_exactly_as_the_spec_says(name):
    """Description and parameters word for word, with the spec's variables
    filled the way LLeMbas fills them, the parameters narrowed by the tool's
    `narrow.llembas`, and the spec's `purpose` added where the tool takes one
    -- nothing else of LLeMbas's own."""
    spec = harness_spec.tools()[name]
    tool = _registry()[name]
    variables = {**tools_service.SPEC_VARIABLES, **tools_service.LLEMBAS_VARS.get(name, {})}
    assert tool.description == harness_spec.fill(spec["description"], variables)
    assert tool.parameters == harness_spec.offered_parameters(name, variables)
    assert "{{" not in json.dumps(tool.parameters)
    # `purpose` exactly where the spec says, with the spec's own words.
    has_purpose = "purpose" in (tool.parameters.get("properties") or {})
    assert has_purpose == (spec.get("purpose") == "purpose"), name
    if has_purpose:
        assert tool.parameters["properties"]["purpose"] == harness_spec.purpose()["schema"]


def test_every_variable_of_an_adopted_tool_has_a_value_here():
    """A variable the CLI fills and LLeMbas does not would be an error at the
    first request; caught here instead."""
    for name in SHARED_ADOPTED:
        declared = set(harness_spec.tools()[name].get("variables") or {})
        given = set(tools_service.SPEC_VARIABLES) | set(tools_service.LLEMBAS_VARS.get(name, {}))
        assert declared <= given, (name, sorted(declared - given))


def test_a_former_name_still_runs_as_the_tool():
    """`aliases.llembas`: a name a transcript or a trained model still uses --
    unless LLeMbas still has a tool by that name, which keeps it."""
    for name, spec in harness_spec.tools().items():
        for alias in spec.get("aliases", {}).get("llembas", []):
            resolved, _args = tools_service.resolve_alias(alias, {})
            expected = alias if alias in tools_service.REGISTRY else name
            assert resolved == expected, alias
    # And the one that changed its arguments: a todo list arrives as a plan.
    name, args = tools_service.resolve_alias(
        "todo", {"todos": [{"content": "Fix it", "status": "in_progress"}]}
    )
    assert name == "plan_write"
    assert args["title"] == "Work" and args["phases"][0]["tasks"][0]["status"] == "doing"



def test_no_offered_tool_is_renamed_away():
    """The spec lists `fetch`, `notes_get`, `memory_add` and others as former
    names of spec tools LLeMbas does not have. Rewritten, each call to them
    came back "Unknown tool" -- 1.3.0 broke every one. A name that was offered
    keeps it, and an alias whose target was not offered is left alone."""
    offered = dict(tools_service.REGISTRY)
    for name in offered:
        assert tools_service.resolve_alias(name, {"x": 1}, offered)[0] == name, name
    # `subagent_run` -> `task` still converts where `task` is offered ...
    assert tools_service.resolve_alias("subagent_run", {"task": "t"}, {"task": object()})[0] == (
        "task"
    )
    # ... and not where it is not: nothing is gained by renaming to a stranger.
    assert tools_service.resolve_alias("subagent_run", {"task": "t"}, {})[0] == "subagent_run"

# --- The prompt texts -----------------------------------------------------------
def _identical():
    for path, entry in harness_spec.index()["prompts"].items():
        if entry.get("scope") == "shared" and entry.get("llembas_text") == "identical":
            for key in entry.get("llembas") or []:
                yield pytest.param(path, key, entry, id=f"{path}->{key}")


@pytest.mark.parametrize(("path", "key", "entry"), list(_identical()))
def test_a_shared_text_marked_identical_is_the_fragment_default(path, key, entry):
    """`prompts/index.json` says which LLeMbas fragment each shared text is, and
    whether the default is that text word for word. Where it says `identical`,
    it has to be: the fragment's default with every variable empty is the spec
    text with every variable empty -- except the one LLeMbas fills with a
    constant (`plan_dir`), which is filled the same on both sides."""
    fragments = {f.key: f for f in prompts.BUILTIN}
    if key not in fragments and path == "blocks/library.md":
        # The vendored 2.0.0 index still names it; spec 3.0.0 makes the text
        # the CLI's alone, and the server's library is gone.
        pytest.skip("core.library went with the library (spec 3.0.0: blocks/library.md is cli)")
    fragment = fragments[key]
    values = {
        name: prompts.PLAN_DIR if name == "plan_dir" else ""
        for name in entry.get("variables") or {}
    }
    ours = re.sub(r"\n{3,}", "\n\n", prompts.substitute(fragment.default, values)).strip()
    assert ours == harness_spec.prompt_with(path, values)


def test_a_renamed_job_tool_keeps_no_cli_only_name_here():
    """`bash_list`, `bash_output` and `bash_kill` are the CLI's former names
    (`aliases.cli`); they were never this server's, so nothing here answers to
    them and the spec scopes their successors `shared`."""
    tools = harness_spec.tools()
    for name in ("job_list", "job_output", "job_stop"):
        assert tools[name]["scope"] == "shared"
    assert set(tools["job_output"]["aliases"]["cli"]) == {"bash_output"}
    assert "report" in tools and tools["report"].get("offered") == "subagent"


def test_the_subagent_texts_are_the_specs_word_for_word():
    """`blocks/subagent.md` is `core.subagent`'s default now, and the two
    built-in agents' instructions are what a helper is given -- the index can
    be flipped to `identical` for all three."""
    fragment = {f.key: f for f in prompts.BUILTIN}["core.subagent"]
    assert fragment.default == harness_spec.prompt("blocks/subagent.md")
    assert set(fragment.variables) == set(
        harness_spec.index()["prompts"]["blocks/subagent.md"]["variables"]
    )
    values = {"name": "explore", "instructions": "Look.", "report": "", "read_only": ""}
    assert prompts.substitute(fragment.default, values).strip() == harness_spec.prompt_with(
        "blocks/subagent.md", values
    )
    for agent in ("explore", "general"):
        assert harness_spec.prompt(f"agents/{agent}.md")


def test_the_execution_tools_are_the_clis():
    tools = harness_spec.tools()
    assert {name: tools[name]["scope"] for name in DEVICE_TOOLS} == dict.fromkeys(
        DEVICE_TOOLS, "cli"
    )


def test_every_hardline_rule_of_the_spec_is_understood():
    """A rule of `hardline.json` is a pattern or a check this server reads
    (`git_push`, spec 3.15.0); one it does not know must fail here, never be
    dropped from the floor without a word."""
    known = {r.id for r in shell.hardline_rules()}
    for rule in harness_spec.hardline()["rules"]:
        assert rule.get("pattern") or rule.get("check") == "git_push", rule["id"]
        assert rule["id"] in known
