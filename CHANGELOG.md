# Changelog

What changed in each release of the LLeMbas server. The release notes are also
at <https://llembas.eu/changelog.html>.

## Unreleased

### Changed

- The Android app recommended to the apps is 1.0.0-beta.18.

## 2.0.0-beta.25 — 2026-12-03

Harness spec **3.15.0** (pinned from LLeMbas CLI 2.0.0-beta.21). Goes out with Desktop 1.0.0-beta.19
and Android 1.0.0-beta.17.

### Security

- **A sign-in posted from another site is refused.** The check that turns
  away a write coming from another site looked only at requests that carried
  the session cookie, and signing in is the one write that needs none: a
  foreign page could post its own credentials and leave the reader signed in
  as somebody else, so that what they did next -- approving a device, saving a
  memory -- landed in that account. The sign-in, sign-up, first-run and invite
  forms are now checked whether or not a cookie is there.
- **A fetched page can no longer hold the server.** Two patterns that reduce a
  page to text tried every unclosed `<title>` or `<script>` against the whole
  rest of the page: 100 KB of them took twenty seconds, during which nothing
  else was answered -- from a page anybody, or a model, may ask to have
  fetched. Both are now found by searching, in a fraction of a second.
- **Addresses that are neither private nor public are refused** by the guard
  on fetched addresses: the shared range that carriers and overlay networks
  use (100.64.0.0/10, where one cloud keeps its metadata service) and the old
  site-local IPv6 range were let through.
- **A token stops when its holder loses the API.** `/v1/usage` and
  `/v1/me/personalization` answered any live token; they now ask, as every
  other route does, whether the account may still hold one of its scopes.
- **An unknown address takes as long to refuse as a known one** at sign-in,
  so the time an answer takes no longer says which addresses have accounts.
- **A custom tool's argument cannot walk its URL with dots.** `..` as a value
  was sent as written, and the request then went to the path above.
- **An upload is read up to the limit and no further**, instead of whole into
  memory before its size is looked at (the composer's upload, and the apps').
- Making a model the default returns only to a page of this administration,
  not to whatever address the form named.
- **Python a model wrote can no longer act as you.** The `python` tool ran
  its code in a worker of the application's own page, and Python in the
  browser can do whatever a script there can -- read your chats, change your
  settings, make an API token, all with your session. It now runs in a sealed
  frame with an origin of its own: no cookie, no way to ask this server for
  anything but Python's own files, and nothing in or out but the call and its
  answer, cut to the tool's limits. A `.py` file's Run button uses the same
  frame.
- **A request may only send so much, decided before it is read.** A form, an
  upload or a JSON body was read whole -- an upload written to disk -- before
  anybody was known to be signed in, so anyone who could reach the server
  could fill its disk. Every address now has a ceiling taken from the
  feature's own limit: small for the sign-in pages, a file's limit for an
  upload, a large fixed one for restoring a backup. Past it the answer is
  "too large" and nothing more is read, whether or not the request said its
  length. An upload to the files is now limited per request rather than per
  file: several files at once share the one limit. The nginx example sets the
  matching ceiling instead of none.
- **An address is connected to where it was checked.** A fetched page, a
  custom tool, a watched address, an MCP server and its sign-in, a push
  service, a provider's result link and the Python download looked a name up
  to check it, then let the connection look it up again -- and a name can
  answer "public" the first time and "the router" the second. The name is now
  looked up once, every address it gives is checked, and the connection goes
  to that address; every redirect is checked the same way. Proxy settings in
  the environment are no longer used for these requests, since through a
  proxy the name is looked up out of reach of the check.
- **Every such request reads only so much, and only for so long.** A page, a
  custom tool's answer and an MCP server's answer are read up to their limit
  as they arrive, rather than whole and then cut, and each request has one
  time limit for all of it -- a server sending a byte now and then no longer
  holds it open. A custom tool redirected to another site no longer takes
  along any header whose name says it carries a key, a token or a cookie.
- **An administrator's password reset signs the account out everywhere** --
  its browsers, its apps and its linked computers, whose tokens are revoked,
  and its open terminals. It used to end only the browser sessions, so a token
  made with a stolen password outlived the reset.
- **Changing your own password says what it signs out.** Your other browsers
  are signed out, as before; apps and linked computers stay signed in, unless
  you tick "Also sign out every app and linked computer", which signs out all
  of them too. In all nine languages.
- **A connection that fails is named, not addressed.** When a model's server
  could not be reached, the message every person saw gave its address -- which
  may be an internal host, or hold a password in it. It now names the
  connection; administrators see the address, without any password, on the
  connection's page.
- **The update helper keeps its own records where only it can write.** Which
  service and web-server templates were applied was recorded inside the
  service account's directory, where that account could have turned a record
  into a link and had the helper, running as root, write through it. The
  records move to a directory of root's own, once, on the next update.
- **A sign-in no longer sends you to another site.** The address a sign-in
  returns to was checked for `//` but not for `/\`, which browsers read the
  same way. Every return address is now checked by one rule.
- **Text a model writes cannot dress itself as the interface.** A model may
  write HTML into an answer, and a class of the application's own on it -- a
  button's, a dialog's -- drew its words as part of the page. Only the classes
  the renderer itself writes are kept.
- **A picture's address on `/v1` opens that picture and nothing else.** The
  address a picture made through `/v1/images/generations` is fetched from
  served any of the account's files to the same token, uploads included.
- A page's style sheet full of unclosed comments no longer takes seconds to
  check.

### Harness

- **Harness spec 3.15.0** (LLeMbas CLI `v2.0.0-beta.21`): a project's agent
  directory is protected under both its names, `.agent` and `.lembas`; the
  settings tool's permission is read from the defaults and the person's own
  rules only; a forced push or a deletion is judged by its refspecs (a push to
  `feature/main-menu` is no longer refused, `:main` and `--delete main` are);
  a team member's `grep` returns no line of a file its `read` would not run
  and names the files left out; files read for a model or a device are read
  only when they are regular files, and never past their limit; `term`
  (LLeMbas TERM) is a known client product.

### Fixed

- **Automatic updates offer three choices, not four.** "Fixes and features"
  and "Every release" did the same, since a new major version is never
  installed automatically; the second is gone, and an instance set to it keeps
  doing exactly what it did.
- **Deleting a group removes what was shared with it**, as its page says.
- **Texts.** The hint for the skills store's remote said "no forge is
  needed"; it now says what a remote is. The automatic-update policies named
  1.2.x and 1.x on a 2.0 instance, and the hint now says that a new major
  version is never installed automatically. A dozen administration hints that
  explained how something is built say what it does instead; the web-search
  hint names the permission as the Groups page does. In all nine languages.
- **Python runs again in its sealed frame.** Chromium would not start the
  worker it runs in ("Python could not start"), because a module worker made
  from a `blob:` address in a frame with no origin of its own is refused; the
  worker is now made from a `data:` address, under the same policy.

## 2.0.0-beta.24 — 2026-12-01

Harness spec **3.12.0** (pinned from LLeMbas CLI 2.0.0-beta.18): *LLeMbas connection 1*, one way
for every product to connect, and *a terminal as the client* — the terminal tools are the CLI's
alone and never offered by the server. Goes out with Desktop 1.0.0-beta.18;
Android 1.0.0-beta.17 follows.

### Fixed

- **Stopping the server takes seconds, not a minute and a half.** With an app,
  a browser tab or a linked device connected, a stop waited on their open
  streams until the service manager killed the process: the server runs the
  application's shutdown only after every connection has closed, and a stream
  of events never closes by itself. The stop signal is now heard first. Every
  event stream ends (the apps' `/api/v2/events` and activity streams plainly,
  so the app reconnects as after any drop); a reply being written is stopped,
  kept and marked interrupted as before -- but while its followers are still
  connected, so the page and the apps get its last frames; a streamed `/v1`
  completion ends with an error frame (`503`, `server_error`) instead of a
  body that merely stops and reads as a finished reply; linked devices are
  closed with `1001`. A request still running after 8 seconds is cancelled,
  and the process ends itself 25 seconds after the signal whatever is left.
- **Deleting a chat no longer fails now and then with "database is locked".**
  A transaction that wrote the blob store first, read the main database and
  then wrote it was refused at once -- whatever the busy timeout -- if anything
  else (the search indexer, a chat being named) had committed in between.
  Deleting a chat that holds a file a device showed is that order. A write
  transaction now takes its lock on both files when it begins
  (`BEGIN IMMEDIATE`); reads are unaffected.
- **The audit log no longer takes a second database connection while its
  caller holds one**, which under load left requests waiting on each other
  for thirty seconds. What is recorded, and that a refused attempt stays on
  record, is unchanged; an event written in the middle of an uncommitted
  change now commits or rolls back with that change instead of being lost.
- **A request no longer holds a database connection while it waits on another
  server**: `/v1/chat/completions`, `/v1/embeddings`, `/api/v1/search`,
  `/api/v1/fetch`, compacting a chat, and the activity panel of an agent chat
  asking its device. A burst of parallel completions and searches could take
  most of the pool for as long as the slowest took.
- **A server that answered with something unreadable is no longer said to be
  unreachable.** A body that could not be decoded was reported as "Could not
  reach ..." by fetching a page, a watched page, the search providers, MCP
  servers, custom tools and the `/v1` relay. It now says the server answered
  and its answer could not be read.
- **Two programs holding the same device token no longer close each other
  once a second for ever.** The link replaced by a newer one is closed with
  its own code, `4409`, on which a device does not dial again (it was a plain
  `1000`). `4403` stays "this token is refused".
- **Every `429` says `Retry-After`**: too many device logins from one address
  and a throttled sign-in say the real wait; "too many replies at once" on
  `/v1` and in the web interface says a short one.
- **Every event stream says something within fifteen seconds.** The keepalive
  comment was decided at the fifteenth second of silence and sent up to two
  seconds later; it is now sent after twelve.

### Added

- **A linked device is sent `_lembas/ping` every 20 seconds** (a notification:
  nothing answers it, and a device that does not know it ignores it), so a
  device can tell a link that died silently from one with nothing to say.
- **Which program last used a token** -- its `User-Agent`, such as
  `llembas-cli/2.0.0` -- is recorded with the token's last use and shown under
  Settings → Devices and on an account's page in Admin. It is the client's own
  word, shown as text, and is not part of `/api/v2`.
- **`min_clients` in `/.well-known/lembas.json`**: the oldest version of each
  client (`cli`, `desktop`, `android`, `nvim`, `vscode`, `tty`) this server
  works with. Empty in this release: no client is too old.

### Changed

- The server's own requests for pages, MCP servers and custom tools identify
  as `llembas-server/<version>` (inside the same "compatible" form as before).
- A link dial-in counts as a use of the device's token ("last used").

## 2.0.0-beta.23 — 2026-11-28

### Fixed

- **The server no longer stops answering when several streams are open.**
  Every open event stream (the apps' `/api/v2` events, schedule events, a
  reply being followed) and every streamed `/v1` completion held one of the
  database pool's fifteen connections for as long as it was open, because the
  request's session was closed only once the response had ended. A few apps,
  browser tabs and a fan-out of subagents emptied the pool; every other request
  then waited thirty seconds and failed until the server was restarted. The
  request's session now closes as soon as the endpoint has returned, before
  anything streams.

### Changed

- FastAPI 0.121 or newer is required (function-scoped dependencies).

## 2.0.0-beta.22 — 2026-11-26

### Fixed

- **Mid-run approval mode changes no longer revert while a turn opens or runs.**
  `device_link.py` now reads live `chat.agent_mode` before and after opening or
  syncing the device session instead of overwriting with the turn-start snapshot,
  and live `mode` events propagate over WebUI SSE, `/api/v2` SSE, and the
  `HX-Trigger: lembas:mode` header so Desktop and WebUI stay in sync.

### Added

- **Context chunks for autocomplete FIM (`/v1/lembas/complete`).** Accepts
  bounded related project context chunks in stable order for KV-cache prefill
  reuse across `/infill` (`input_extra`), completions, and chat FIM backends.

### Changed

- Recommended beta Desktop version in `app_releases.json` moved to `1.0.0-beta.17`.

## 2.0.0-beta.21 — 2026-11-26

### Fixed

- **Switching an agent chat's approval mode mid-run takes effect immediately.**
  Changing `agent_mode` (for example from *Edit* to *Auto* while an agent turn
  is actively running) now pushes `session/set_mode` to the linked device right
  away so every subsequent tool call uses the new mode instead of waiting until
  the turn stops and a new prompt is sent. Device-clamped `mode` events
  (`remote.max_mode`) are also synced back to the chat for all sessions.
- **Logo preview on Administration → General stays inside its frame.** Added a
  bounded default size on `.brand-mark` so large uploaded logos render cleanly
  in the preview row without overflowing the card.
- **Ctrl+Shift+V no longer pastes twice in the web terminal.** Prevented the
  browser's native paste action when the clipboard API handles `Ctrl+Shift+V`.

### Changed

- Recommended beta app versions in `app_releases.json` moved to Desktop and
  Android `1.0.0-beta.16`.

## 2.0.0-beta.20 — 2026-11-24

### Added

- **One collection of skills and a store of notes for every agent connected to the
  instance, served over the server's MCP endpoint.** Skills (how things are done here)
  and notes (what was found out: plans, findings, incidents) are kept by LLeMbas as
  files in a git repository in the data folder -- `skills/<name>/SKILL.md`, the format
  other harnesses read, and `notes/<name>.md` with a header of subjects, kind, summary,
  dates, author and "last confirmed". It works with no setup, and every change is a
  commit that says who made it: the account, the harness (the MCP client's own name),
  the token it came with, the model, the session and the reason. What a client says
  about itself -- its harness name, a model only it named -- is kept as its claim and
  shown as "said by the caller"; nothing is decided on it. A file's header fields are
  written by the server alone: text handed in as a body is only ever a body.
- **Found cheaply, read in parts.** What a client is told as it connects is a few lines:
  how skills and notes work here, the categories with their counts, a handful of main
  skills, and when to look further. The **main skill** is one call away: your own
  conventions, and a list of pointers LLeMbas generates -- one list up to 10 skills; by
  category up to 10 in each; a pointer to the category and up to 3 main skills above
  that; groups inside the category and up to 5 above 25; never more than 50 pointers,
  the largest category giving way first. Main skills are the pinned ones, then the most
  read lately (a read counts once per account and day); what every client is told as it
  connects names only the ones an administrator pinned. A skill and a note are read by their outline, then one section; a search
  by words (and by meaning, where the instance has an embedding model) is underneath.
- **Seventeen tools on `/mcp`, beside `memory`:** `skills_main`, `skills_category`,
  `skills_search`, `skill_outline`, `skill_read`, `skill_add`, `skill_edit`,
  `skill_history`, `skills_policy`, and for notes `notes_lookup`, `note_outline`,
  `note_read`, `note_add`, `note_append`, `note_change`, `note_confirm`, `note_archive`.
  A token that reaches the memory reaches them, for an account that may use skills.
- **You decide how agents may change them: manual, approve, or auto.** *Manual*: only a
  person edits, by hand. *Approve*: an agent's change waits in LLeMbas's own queue, shown
  as a diff beside the reason and who asked, until a person approves or rejects it with a
  word the agent can read. An approval is of the text the page showed: if the file has
  moved on since, the change is looked at again first. *Auto*: applied at once. The level alone decides, on every
  route. Adding a note, adding to one and confirming one are free by default; changing
  or removing what somebody else wrote -- another account, or another token of the same
  account -- follows the same three levels, settable per kind of note. Who approves is a setting.
- **Notes stay in the data group they were written under.** Skills are shared and
  general; a note is seen in its data group, or everywhere when it or its kind is
  shared. A call made for a session reads and writes that session's data group; any
  other call the default one. A note is filed under its data group's own folder, so a
  note of another group does not show even through the name a new one gets.
- **Any git repository as an optional remote**, over https with a token or ssh with a
  key, both stored encrypted and never shown again; no forge is needed. LLeMbas pushes
  after each change and takes the remote's changes when they follow on from its own.
  When both sides have changed it stops and says so -- it never merges -- and offers one
  way out that loses nothing. A remote that already holds skills is adopted. What
  arrives from the remote is taken as your own edit and shown in the history as from
  the remote. git runs with no hooks, no prompt, time limits and a size limit, and a
  configuration LLeMbas rewrites to a known minimum, so nothing in a repository or a
  restored backup can run a command; what a remote sends is checked before it becomes
  files (no links, no names that differ only by case, a bound on the whole).
- **Skills and Notes in the web UI**: the skills by category, a skill's page with its
  history and an editor, pinning, the main skill's prose beside the list agents are
  given, the queue; notes by subject, kind and status, and a note's page; and
  Administration → Skills and notes for the levels and the remote.
- **For the apps: `GET /api/v2/skills`, `/skills/{name}`, `/notes` and `/notes/{name}`**,
  read-only (fixtures `skills.json`, `skill.json`, `notes.json`, `note.json`).

### Changed

- **The instance's shared skills are one collection.** What the first organisation kept
  as files in `/skills/` is brought into the new store once, at the first start -- after
  that a file written there is an ordinary file, and says so -- and a chat's
  `skills_list`, `skill_view` and `skill_manage` read and change shared skills there --
  so a model's change to a shared skill now follows the policy above instead of the
  folder's write access. A person's own `~/skills/` and a project's `skills/` are as
  they were.
- **A backup holds the skills and notes store**, and a restore puts it back.
- `/mcp` answers `initialize` with an `Mcp-Session-Id`.

## 2.0.0-beta.19 — 2026-11-24

### Added

- **Autocomplete for an editor: `POST /v1/lembas/complete`.** The text before the cursor
  and the text after it go in (`prefix`, `suffix`, and optionally `path`, `language`,
  `model`, `max_tokens`, `stream`); the text to insert comes out, whole or streamed. The
  model's own server is asked the way it can answer: llama.cpp (also behind llama-swap)
  through `/infill`, Ollama through a completion with a `suffix`, DeepSeek through its
  fill-in completion, and everything else -- Anthropic included -- with a strict chat
  prompt, thinking switched off where the model has the switch and its lowest effort
  asked for otherwise. A server whose model cannot fill in says so once and is asked as
  a chat for the next hour. Only the inserted text comes back: no code fence, no thinking,
  no repetition of the line being completed or of what follows the cursor. A client
  that closes the connection cancels the request at the model's server, also before
  the first word. At most 64 KiB on each side of the cursor (more is a 413 that says
  so), 128 tokens unless asked and 512 at most, four completions at once for one
  account. Completions are counted in a rate of their own (600 a minute for one token
  unless the instance says otherwise, `api_completions_per_minute`), so typing never
  uses up the rate a device's chat and library calls need; asked too fast, the answer
  is a 429 that says so in words and when to ask again. Counted and priced like any reply, never priced on a subscription's
  connection, and never stored: no chat, no message.
- **An agent can show you a file that is not text, and the chat draws it by its kind.**
  The `show` tool used to take text files only. A picture, a recording, a video, a PDF
  or a 3D model is now shown in the conversation itself -- a player or a sealed viewer
  with *Open in Files* and *Download* under it -- and any other file as its name with
  the same two buttons. Whether the chat's model can read that kind of file does not
  matter: showing is not reading, and nothing shown this way is sent to a model. In a
  chat on the server the card is the file in your tree itself; from a linked computer
  (LLeMbas CLI with harness spec 3.11.0) the file is fetched over the link and kept in
  your `Generated/` folder, so it outlives the chat. At most 64 MB a file; a larger one
  is refused in words and the agent gives you the path instead. What a file is, is
  read from its bytes, never from its name or from what the computer called it. For
  the app engineers: *Files an agent showed* in the wiki's `App-API.md`, and
  `tool_media_shown.json` among the contract files.
- **The files of a linked computer, in Files and for the apps.** A computer linked with
  LLeMbas CLI carrying harness spec 3.11.0 shows the folders it shares as one more place:
  in the web UI's Files page (the tree, and a row at the top of the first page) you can
  browse them, open a file, edit a text file, upload and download. The apps get the whole
  set under `/api/v2/devices/{id}/fs`: list, one entry, a text file with its hash, save,
  the raw bytes, upload, make a folder, rename, move, copy, delete and search. The
  computer decides everything -- which folders, what is protected, whether it is
  read-only, whether git's internals and other files that run code may be changed from
  here -- and its own sentence is passed on when it refuses. A save names the content it
  was made from: a file that changed on the computer meanwhile is not written over
  unseen. Deleting goes to the computer's trash, and where it has none you are asked
  first. Only your own linked computers, whoever you are on the instance. For the app
  engineers: *A linked computer's files* in the wiki's `App-API.md`, the `device_fs_*`
  contract files, and `files`, `files_writable` and `files_that_run_code` on each of
  `GET /api/v2/devices`.
- **A message can say what you are looking at in an editor.** An app with an editor
  (LLeMbas Desktop's workspace) sends, beside the message, the file in front, the cursor,
  the selection, the diagnostics and the other open files. A chat on a linked computer
  hands it to the computer with the prompt; a chat on the server says it to the model in
  one short block after your words. It is never part of the text of your message, nothing
  is read because of it, and a file's name or a selection cannot close the block early.
  For the app engineers: `editor` on `POST /api/v2/chats` and `POST
  /api/v2/chats/{id}/messages`, `message_editor.json`.
- **An edit a linked computer asks about arrives with its diff.** In the mode that asks
  before every edit, the approval card an app is sent carries the change as text, one
  entry per file (the text before, the text after), for the app's own diff view. For the
  app engineers: `diffs` on a card's item, `event_ask_edit.json`. The web page's card is
  as before.
- **Two models for an editor, kept in your account.** *Autocomplete* and *main* (the
  model that answers a question about your code, rewrites a selection and starts a
  chat in an editor) are two separate settings under Settings › Models, and may be the
  same model. They follow you to every editor and app signed in as you: `GET` and `PUT
  /v1/lembas/editor`, and the same on `/api/v2/editor` for the apps (contract files
  `editor.json` and `editor_unset.json`).
- **For administrators: the instance's autocomplete model, and which models may be
  used for it.** On a model's page, under Capabilities: *Allowed for autocomplete*
  (while no model is ticked, people may choose any of their chat models; once one is,
  only the ticked ones) and *Make this the autocomplete default* -- what a person
  completes with until they choose their own. With no default set, autocomplete waits
  for each person's choice.

### Fixed

- **A chat is shown also to somebody who has no model on this server.** A person whose
  chats all run on a linked computer, and who may use no chat model here, got the "No
  models available" card in place of their conversation. That card is a fresh
  install's; an existing chat is always drawn.

## 2.0.0-beta.18 — 2026-11-24

### Added

- **An app with a chat open is told when a reply starts that it did not ask for.** A
  schedule firing into the chat, a finished background job's note, a subagent waking its
  lead, a turn a linked computer started by itself: the chat used to stay as it was until
  it was opened again. `GET /api/v2/events` now sends a `reply` frame (`{chat_id,
  message_id, live}`) whenever a reply starts in one of your chats, and at once for every
  reply being written when the stream is opened. For the app engineers: *A reply the app
  did not start* in the wiki's `App-API.md`, and `event_reply.json` among the contract
  files. The web page already learned of such turns by itself.
- **An app is told when a reply ends, too.** The `reply` frame of `GET /api/v2/events` is
  sent once more when a reply is over (`live: false`), however it ended, so a chat list
  can show "writing" and clear it without asking again. For the app engineers:
  `event_reply_end.json` among the contract files.
- **An app can send or discard a message that waits.** `POST
  /api/v2/chats/{id}/messages/{message}/send` and `…/discard` are the page's "Send now"
  and "Discard" for an app -- for a message queued behind a reply, and for one a linked
  computer may or may not have received (`origin` `unsure` or `carried`). For the app
  engineers: *A message that waits* in the wiki's `App-API.md`, and four new contract files.
- **A message you type while the main agent answers a subagent or a finished job goes into
  that answer** -- with a linked computer whose LLeMbas CLI carries harness spec 3.10.0
  (the next CLI beta; it lists the capability `harness_turns`). The message is shown in
  the reply at the point the agent took it in, as one typed during any other reply is. If
  the agent had already finished, the computer hands the message back and it is sent as
  the next turn by itself. With an older CLI the message waits and is sent when that
  answer is done, as before.

### Fixed

- **A linked computer whose connection drops for a moment no longer ends the answer its
  main agent was writing by itself.** The reply used to stop there with "link dropped" and
  the part written so far, for good. It now waits for the computer to connect again and
  carries on; if the answer finished meanwhile, the whole of it is read from the computer.
- **A message handed to the computer just before the connection dropped or the server
  restarted is never sent a second time on a guess.** Where the computer says what became
  of it, the chat follows that. Where it cannot be known, the message waits with *"It is
  not known whether this reached the computer"* on it, and you send it again or discard
  it. Sending it again is safe with a CLI that carries spec 3.10.0: the computer
  recognises the message, does not run it twice, and the chat shows it as delivered or as
  held there for the agent's next turn. After a server restart, a reply that had taken a second message in used to send that
  message again as a turn of its own.
- **Several short answers of the main agent in a row each get their own place in the
  chat.** When two or three subagents reported within moments, one reply could hold the
  text of all of them and the others none; and a message you typed in that same moment
  could take the place of the agent's answer, whose note was then never shown.
- **A scheduled run with a team reports its final answer, not its first.** A run in a chat
  on the server was recorded as finished when the lead first replied, while its members
  were still working. It now lasts until they have reported; the answer and the report are
  from the lead's last reply, and members at work count as the run being active.
- **Regenerating or editing during an answer the computer started by itself says it cannot
  be done -- without stopping that answer first.**
- **"The reply to this was not recorded" is no longer shown under a scheduled run that
  chose to say nothing.**
- **The app's event stream closes when its sign-in is revoked or the account is switched
  off**, within half a minute, instead of staying open.
- **A message typed while the main agent was answering by itself is never lost.** With a
  CLI that accepts such a message, one that arrived just as the answer ended stayed in the
  chat looking delivered and never reached the agent. It is now sent as the next turn,
  exactly once.
- **After a restart of the server, an answer the main agent was writing by itself is taken
  up again as that answer.** The server asks the computer about that very turn: it follows
  it while it runs and reads it from the computer's history once it has ended. A subagent's
  report is never sent to the computer a second time as if you had typed it, also when
  the computer itself restarted meanwhile -- the reply is then closed as it stands. With
  two reports in a row, the first reply no longer takes the second one's text. (Needs the
  CLI with spec 3.10.0; an older one is asked as before.)
- **An answer the main agent gave while the server was restarting appears in the chat.**
  A report that arrived during the restart used to leave nothing behind: neither the note
  nor the answer. An answer still being written when the server is back is followed from
  there and completed from the computer's history; one that had already ended is read
  from the history the next time the server reads it for that chat. (Needs the CLI with
  spec 3.10.0.)
- A message typed while an older CLI's main agent answered by itself was offered to the
  computer every half second and refused each time until the answer ended. Nothing is
  sent to such a computer during that answer now; the message goes when it is over.
- **In an agent chat, the main agent's answer after its subagents or background jobs
  finished is written into the chat.** When a job or a team member finishes, the linked
  computer tells its main agent, and the agent answers. That answer never reached the
  chat: it showed the note ("Background job") and then an empty reply, and you had to ask
  what had happened. The server had taken the computer's own turn for one typed in the
  browser and sent the note back to the computer instead of following the answer.
- **Two notes in a row each get their answer.** When a second job finished right after the
  first, the second answer could be lost the same way (an empty reply).
- **An empty reply left by this is said to be one**: "The reply to this was not recorded."
  under the note, instead of a blank bubble. The answers themselves were never stored and
  cannot be brought back; ask the agent again in that chat.
- An answer to a note is no longer offered *Regenerate* in a way that asked the computer
  to rewind to a turn it never had; it is refused here, as for a turn typed in the
  computer's terminal.
- **The chat stays where you are.** The position of the conversation was measured in a
  real browser on every painted frame, through a whole conversation, at desktop and phone
  width, and what moved it was fixed:
  - **When a reply ended, the page lost the whole reply's height for a moment.** For a
    frame or two the finished reply was drawn as a small placeholder: after a long reply
    the view jumped by thousands of pixels and back -- to your prompt, or to the top of a
    new chat. Often the page then stopped following replies altogether, and the next one
    was written below the screen. Both are gone.
  - **A reply ending no longer shifts the page.** The two rows under a reply (what it is
    doing and its counts; then its counts and its buttons) are the same height while it
    is written and when it is finished. Everything on the screen used to slide down by
    28 to 39 pixels at the end of every reply.
  - **At the bottom, you stay at the bottom** when the message box grows as you type, when
    a phone's keyboard opens, and when the window is resized. The newest lines used to go
    under the message box and stay there.
  - **Opening a tool's or a thought's block keeps the line you pressed under your
    pointer**, and closing it at the end of the chat follows new replies again. It used to
    leave the page not following, with nothing to scroll to bring it back.
  - **A picture and a video have their size before they have loaded.** A generated or
    attached picture was nothing until its file arrived and then up to a third of the
    screen, which pushed everything below it down -- as you scrolled up through a chat
    with pictures in it. A video is drawn in its own shape from the start.

## 2.0.0-beta.17 — 2026-11-19

### Added

- **More than pictures: edited pictures, video, music and 3D models.** A model in a chat
  can now be asked to change a picture you gave it, and to make a short video, a piece of
  music or a 3D model of an object in a picture. Each is its own tool (`image_edit`,
  `video_generate`, `music_generate`, `model_generate`), offered only where something is
  set up to make that kind of thing, and each is switched on by itself under Admin › Media,
  which has a tab per kind: the default source, the price, and the limits.
  - **From your own ComfyUI**: a workflow now has a *kind*. A workflow of kind video, music,
    3D model or picture edit is what a ComfyUI makes that kind with. Input pictures are
    uploaded to the ComfyUI, and the file a run saves is found whichever node saved it.
  - **From a provider**: picture editing on OpenAI-compatible connections (`/images/edits`)
    and on Alibaba Cloud Model Studio; video on Alibaba Cloud Model Studio, the Token Plan's
    `wan3.0-video` included. A provider's plan serves these to a person in a chat only, never
    to a scheduled run, as it does chat.
  - Nothing here was tried against a real ComfyUI or a real provider before this release:
    see *Starter workflows* below, and expect the first run to need a look.
- **Long generations run in the background.** A video, a track and a 3D model take minutes.
  The reply no longer waits: it says the work has started and ends; a card in the
  conversation shows the state and the time, with **Cancel**; and when the thing is ready
  the chat is told and the card becomes the player. A job survives a restart of the server
  (nothing is started twice), has a deadline, and can be cancelled -- on a ComfyUI it is
  taken out of the queue or interrupted; a provider is asked, and where it will not stop a
  task that already runs you are told that it may still be charged. How many one person
  may have going at once is a setting (2).
- **Everything a model generates is in your Files**, under `Generated/` in your home, with
  a dated name, never written over, and with the chat that made it in its history. In the
  conversation it has a player (video, sound), a 3D view, or is a picture as before, each
  with *Open in Files* and *Download*. A file you rename or move still plays in the chat.
- **Import a ComfyUI workflow.** Paste or upload a workflow exported with *Export (API)*:
  the server reads it and proposes where the placeholders go -- the prompt and the negative
  prompt by which input of the sampler each feeds, the seed and the sampling values, the
  size, the input picture -- and what kind of thing it makes. You tick what you agree with;
  nothing is changed that you did not agree to, and nothing is saved until you add it. A
  file saved from ComfyUI's interface (not the API export) is refused with how to export
  the right one.
- **Starter workflows** for picture editing (Qwen-Image-Edit), text to video and picture to
  video (Wan 2.1), music (ACE-Step) and picture to 3D (Hunyuan3D 2.0), on a ComfyUI
  connection's Workflows tab. Each names the model files your ComfyUI must have and where
  they go. **They have not been run against any ComfyUI**: a starter is added switched off,
  its page has **Test this workflow**, which runs it once and says what came back or what
  failed, and it should be switched on once that passes.
- **New placeholders for workflows**: `{{image}}`, `{{image2}}`, `{{mask}}`, `{{seconds}}`,
  `{{fps}}`, `{{frames}}`, `{{lyrics}}`, `{{tags}}`, `{{mesh_quality}}`. A workflow's page
  lists which it uses, which its kind requires, and which model files it names.
- **Sound and video can be attached to a message.** They are played in the conversation
  and can be named to a tool; they are not sent to the model.
- **For apps (`/api/v2`)**: generated files and jobs on tool calls (`media`, `media_job`),
  `GET /media/jobs`, `GET /media/jobs/{id}`, `DELETE /media/jobs/{id}`, and a file's bytes
  by its id (`/files/raw?node=`).

- **Every endpoint is a connection.** A ComfyUI and a speech server (anything that
  speaks OpenAI's `/audio/transcriptions` and `/audio/speech`, such as whisper.cpp or
  Kokoro) are connection types now, beside the providers of chat models -- several of
  each if you have them. *Add connection* starts by asking what is at the address.
  - **What the upgrade does to your settings.** At the first start, the ComfyUI address
    and the speech addresses you had typed under Admin › Image generation and Admin ›
    Audio become connections named *ComfyUI*, *Speech to text* and *Text to speech*
    (one named *Speech* where both directions used one server and one key), with the
    same address and the same key, still encrypted. Your checkpoints become that
    ComfyUI's models, your workflows are attached to it, and your speech models, voice,
    speed, format, language and prices become models of the speech connection. The
    defaults keep pointing at the same things; dictation, read-aloud, pictures, the
    usage page and `/v1` answer as before. Nothing is retyped and nothing is removed:
    the old settings stay where they were, unused, so an older release run on the same
    database still finds them. A provider you had already chosen as a default stays
    the default; the *use its own* switches and the ticked models of your connections
    are untouched. A later start changes nothing.
  - To undo it: an older release run on this database reads the old settings as it
    always did, and shows the new connections as extra lines under Connections, which
    can be deleted there.
- **A capability on every model**, and **one list of models**: chat, embedding, speech
  to text, text to speech and pictures in one place, with a filter by capability, by
  connection, by on or off, and a search. A ComfyUI's models are its checkpoints.
  `/v1/models` and `/api/v2` model objects say `capability` (beside `kind`, which stays).
- **A page of its own for every model.** A media model has options it did not have: a
  speech model its voices, default voice, speed, format and language hint; a picture
  model its sizes and negative prompt; a ComfyUI checkpoint also its own steps, CFG,
  sampler, scheduler and its own price per picture. Each applies where the request
  and the person have no opinion of their own.
- **Test on a model's own page** for a speech model and a checkpoint, and on a
  connection's page. A provider's picture model has no test: it would be a picture
  somebody pays for.

- **A viewer for every kind of file**, on a file's page and where a chat shows a file:
  - **Pictures, and SVG as a picture.** An SVG is drawn as an image and nothing in it runs;
    its source is still there to edit.
  - **Sound and video** play in the page, and can be sought.
  - **PDF**: its pages, drawn in the page, twenty at a time.
  - **Tables** (`.csv`, `.tsv`) are laid out as a table that scrolls in its own box, with
    *Show as text* beside it. The first 1,000 rows and 60 columns are laid out; the text
    always has all of it.
  - **Notebooks** (`.ipynb`), read-only: every cell, with what it printed and the pictures it
    made. Nothing in a notebook is run, and an output written as HTML is named, not drawn.
  - **Archives** (`.zip`, `.tar`, and a tar under gzip, bzip2 or xz): a list of what is
    inside, with sizes. Nothing is unpacked.
  - **3D models** (`.glb`, `.stl`, `.obj`, and a `.gltf` that carries its own data): the
    model's shape, with each material's colour and its picture, to turn with the pointer and
    zoom. A preview: no animation, and a model stored compressed (Draco, meshopt) is offered
    as a download instead.
  - **Anything else** says its size and type and offers the download.
- **Rename from the file's own page**: the pencil in the bar above a file. The page comes back
  on the file under its new name.
- **MCP servers can be signed in to with OAuth.** Admin › MCP servers › a server › *Credential*
  now asks how the server is signed in to: nothing, a secret this instance sends (as before),
  or **OAuth**. With OAuth nothing else has to be typed for most servers: where to sign in is
  read from the server itself, and this instance registers with its provider by itself. For a
  provider where applications are registered by hand there are fields for a client ID, a
  client secret and scopes; the form shows the redirect address to register there.
- **Each person signs in with their own account** -- Settings › Security › *Sign-ins to MCP
  servers*, or *Sign in* on the server's row for an administrator. The browser goes to the
  provider's page and comes back to this instance. A server's tools are offered only in the
  chats of a person who is signed in to it. The list says how each sign-in stands: signed in
  (as whom, when the provider says), not signed in, or **needs sign-in** when the provider
  stopped honouring it -- then its tools are withdrawn until somebody signs in again, instead
  of failing in the middle of a reply. *Sign out* forgets the sign-in and asks the provider
  to withdraw it where it has a way to.
- **One shared sign-in instead**, a switch on the server, off unless you turn it on: an
  administrator signs in once and everyone allowed to use the server acts as that account.
  Whatever that account may read or change there, every one of them may, through a model.
- A sign-in is kept encrypted like a connection's key, renewed by itself before it runs out,
  and never shown. It is sent to the server it was issued for and to nowhere else. Changing a
  server's address or its client signs everyone out of it.
- **For the apps: `GET /api/v2/mcp`** lists the MCP servers a person's chats may be offered,
  each with the state of its sign-in (`ready`, `signed_in`, `signed_out`, `needs_signin`) and,
  where the person has to sign in, a page of the instance to open in a browser.
- **Files can be copied.** *Copy to…* in a file's or a folder's menu asks for the folder and
  puts a copy there -- a folder with everything in it. A name that is already taken is never
  overwritten: the copy is called `notes (2).md`. A copy costs no space (it names the same
  contents) and starts with a history of its own.
- **Move and Copy ask for the folder in a picker**, a tree of your folders that opens as you go,
  instead of a path you had to type.
- **Several files at once.** Tick the box at the start of a row (or the one in the heading, for
  everything) and the bar above the list becomes *N selected*: move, copy, delete, or
  **download as a zip**. Each file is done by itself -- when one cannot be moved, the others
  still are, and the page says how many were done and why the rest was not.
- **The trash can be emptied**, and one thing in it removed for good. Until now what went to
  the trash stayed there for ever.
- **An upload limit for Files**, and one for a download as a zip: Admin › Extraction › *Files*,
  512 MB a file and 2,048 MB a zip unless you change them. A file over the limit is refused with
  a sentence that names it and the limit; nothing of that upload is kept.
- **Sound and video can be sought.** A file's download answers `Range`, so a player can jump
  to the middle of a recording without fetching all of it first.
- **For the apps (`/api/v2/files`)**: copy, save a text file (refused with what the file holds
  now when somebody else changed it meanwhile), download any file with `Range`, the trash
  (list, restore, remove for good), a file's versions (list, restore), move/copy/delete for a
  list of paths with an answer for each, and a zip. Every file now says what it is
  (`file_kind`: `markdown`, `code`, `text`, `html`, `image`, `svg`, `pdf`, `audio`, `video`,
  `table`, `notebook`, `model3d`, `archive`, `binary`).
- **For the apps: which connection a model is on.** A chat, a message, a schedule and a
  schedule's run carry `model_ref` (`provider/model`) beside `model`, from the connection they
  were actually given. A schedule can be created or changed with such a ref.
- **For the apps: where a file is now, and what is inside an archive.**
  `GET /api/v2/files/node?id=` answers a file's current path, name, directory and kind by its
  id (and whether it is in the trash), so a generated file that was renamed or moved still
  opens. For an archive, `GET /api/v2/files/content` carries `archive`: the same capped
  listing the page shows (`entries` of `{name, size, dir}`, `total`, `truncated`), or why
  there is none.
- **`LEMBAS_PUBLIC_URL`** (optional): this instance's own address. Where it is set, an MCP
  server's sign-in provider always sends people back to it, whatever hostname a request came
  to.
- **A client ID typed for an MCP server is pinned to its provider.** The first sign-in
  records which provider the server named; the server's form shows it. If the server later
  names another one, the sign-in is refused and the client secret is sent nowhere, until an
  administrator presses *Re-pin* (which signs everyone out of that server).

### Changed

- **Admin › Connections is a list**: one line per connection -- what it is, what it
  offers, whether it answers. A line opens the connection's own page, in tabs with
  addresses of their own: Overview (address, key, the type's options, Test), Models,
  Media (the *use its own* switches and which of its media models are on), Workflows
  on a ComfyUI, and Remove.
- **Admin › Models is a plain list**, and a model's page is in tabs: General, Limits
  and reasoning, Prices, Capabilities. Each tab has its own Save, which writes that
  tab only. The switch at the end of a line turns a model on or off at once.
- **Admin › Audio and Admin › Image generation are one page, Media**, with a tab for
  speech to text, text to speech and pictures: whether it is on, the default model --
  chosen from the models you have added -- the order sources are tried in, and what is
  no single model's (the review of generated pictures, the limits, the instructions,
  the drawing defaults). No address and no key there any more. The old addresses lead
  to it.
- A ComfyUI's *Preserve VRAM*, its timeout and its default workflow are that
  connection's, so two ComfyUIs can differ. A workflow belongs to a ComfyUI (or to
  every one) and is offered only where that one draws.
- The health round no longer asks a ComfyUI or a speech server for a list of chat
  models; Test asks each its own question.

- **A PDF and a 3D model are never opened by this application's own pages.** They are drawn
  inside a sealed frame that can reach neither your account nor the network, the way an HTML
  file is. An SVG is given out as a picture only where a browser asks for a picture; opened
  in a tab of its own, its address is a download.
- **What a file is, is read from the file.** Its kind and type come from its name and its first
  bytes, never from what the browser or an app said when it was uploaded. A picture called
  `notes.txt` is shown as a picture; text called `photo.png` is shown as text and is never
  handed to the browser as an image. AVIF pictures are shown like PNG and JPEG. An SVG is
  shown as its source and downloaded as a file -- it is a document that can carry script, and
  is never served as a picture from this application.

### Fixed

- **A generation is not ordered twice, and one that was paid for is not lost.** (Found in
  review, before this release.)
  - When a request to make a video, a track or a 3D model was sent and no answer came back,
    it was treated as a refusal and started again on the next source. It is now followed
    where it can be (a ComfyUI run is looked for by its id) and otherwise reported as
    "may have been made and charged"; only an answered refusal moves on to another source.
    Pictures and picture edits are no longer ordered from a second provider in that case.
  - After an outage longer than a job's deadline, a result the far side had finished was
    given up on unread. It is asked for once more first, and collected and counted.
  - An edited picture's cost was not counted when the copy into Files failed.
  - On a provider's plan sold for your own turns only, a finished job no longer starts a
    reply by itself: its card shows the result. And the reply to any finished job is not
    offered the generation tools.
  - "Generated but could not be saved" now also tells the model not to order it again.
- **Trash: a file somebody shared with you read-only stays out of your reach there.** Access
  to a trashed file was judged by where it had been, so somebody who could write in a shared
  folder saw every file trashed from it, including ones shared with them read-only, and could
  remove them for good; "Empty the trash" removed other people's trashed files in any folder
  you could write. Your trash is now what you put there or own; removing for good is for
  the owner (or somebody with full rights on the file itself, and on everything inside it).
- **Moving a folder no longer moves an older, trashed folder of the same name with it.**
  Restoring that one later put it under the new place.
- **MCP sign-in**: signing in from a second hostname of the same instance no longer signs
  everyone else out at their next renewal; signing in again while a renewal was on its way no
  longer loses the new sign-in; a provider's answers are read with a size and a time limit;
  sign-ins dropped by a change or by deleting the server are withdrawn at the provider;
  the token asked for is always for the server's own address, also where the server's
  metadata names its whole host; the list of a server's tools is no longer whatever the
  first person to sign in was offered. Switching a server to one shared sign-in ends each
  person's own.
- **A crafted archive could make the server read gigabytes** when its file page was opened:
  a zip's directory and a tar's long-name headers are now bounded where they are read, and
  at most two archives are read at once. Real zip64 archives are listed now.
- Copying a file twice at the same moment could answer with a server error; one copy makes
  at most 5000 items; two saves of one file based on the same content can no longer both
  succeed; a backslash in a file name is not a path inside a downloaded zip.
- **A model no longer orders a failed paid picture again by itself.** When a provider's
  image model failed, the model was told only that it failed, and on one instance it then
  asked for the same picture three more times. A failure now tells it to stop and say what
  happened, and to try again only if you ask. The same holds for every new generation tool.
- **"Could not reach …" is no longer said about an answer that arrived.** When a provider
  answered and the answer could not be read, the message blamed the network. It now says
  that the endpoint answered and its answer could not be read.
- **Admin › Media showed no tab as the open one.** Speech to text, Text to speech and
  Pictures are link tabs; the one you were on was not marked. It is now.
- **"New file" can no longer write over a file of the same name.** Making a file checked
  for the name and then wrote; two creations at the same moment, or an app saving a "new"
  file under a name that existed, replaced what was there (as a new version, so nothing was
  lost, but nothing said so). A creation is now refused by the tree itself when the name is
  taken; apps ask for it with `create: true` on `PUT /api/v2/files/content` and get a 409.
- **A file with a long name that cannot wrap no longer pushes its own page off the window.**
  The bar above the file grew as wide as the name, and the download and version buttons and
  the file itself ended up beyond the edge, on a phone and on a desk alike.
- **With one model id on two connections, a schedule could not be given the second one.** The
  schedule form listed both under the same value and saved whichever came first. It now names
  each with its connection, and keeps the one you chose.
- **The same mix-up in two smaller places**: a chat's settings showed the *other* connection's
  model prompt as the inherited one, and an agent chat's model badge its name.
- **An app showed the wrong connection for such a chat** (the reply itself always went to the
  right one): the server sent only the model id, and the app took the first match. See
  `model_ref` above.

## 2.0.0-beta.16 — 2026-11-18

### Fixed

- **A connection's own speech and pictures on Alibaba Cloud Model Studio failed** with "Error -3 while decompressing data: incorrect header check". The provider compresses its answers; the answer was read, and its copy still said it was compressed, so it was undone a second time. Nothing was wrong at the provider, although the message said it could not be reached.

## 2.0.0-beta.15 — 2026-11-18

### Added

- **Media from connections: a connection can carry its own speech and image models.** Until
  now speech was the two endpoints under Admin › Audio and pictures the one ComfyUI, for every
  chat. Those stay, as the **defaults** -- nothing an instance has configured behaves
  differently. On top of them a connection (Admin › Connections › *Speech and pictures*) may
  list models for speech to text, text to speech and image generation, each ticked on its own
  and priced on its own (per minute, per million characters, per picture, in the connection's
  currency), with two switches: *use this connection's own speech models for its chats* and
  *use this connection's own image model for its chats*. With a switch on and a model ticked,
  a chat whose model is on that connection uses it; every other chat stays on the defaults.
  - **Known providers are pre-filled, any OpenAI-compatible one is typed.** OpenAI's and
    Alibaba Cloud Model Studio's two types show the models their documentation names,
    switched off, for you to tick; an OpenAI-compatible connection takes the model ids you
    type and uses `/audio/transcriptions`, `/audio/speech` and `/images/generations` on its
    own base URL and key. Alibaba's speech and pictures go through its own API on the same
    host and key (it has no OpenAI-shaped route for most of them); what it answers with -- a
    link that expires -- is fetched at once and stored or streamed from here, never linked.
  - **One fallback, in one direction.** When a connection's own model does not answer
    (unreachable, refused, a used-up quota), the instance's default answers instead, once,
    and says so: on the image tool's result, and as a note when a dictation or a reply read
    aloud was served by the default. A chat on a local model is never sent to a cloud
    connection's media -- unless you make that connection's model the default yourself: Admin
    › Audio and Admin › Image generation now say plainly that they are the defaults "for
    connections without their own" and offer *Default source*: the endpoint (or ComfyUI) as
    before, or a connection's model.
  - **Which chat.** Dictation and read-aloud use the connection of the chat's current model,
    or of the model chosen in the composer before the chat exists. `POST
    /v1/audio/transcriptions`, `/v1/audio/speech` and `/v1/images/generations` take `chat_id`
    (one of the caller's chats) or `chat_model` (a model id from `/v1/models`) for the same;
    without either they are served by the default, as before. Every answer names its source
    in `X-Lembas-Source`, with `X-Lembas-Fallback: 1` when the first one tried did not answer.
  - **A plan's media is for a person's own turn.** On an interactive-only connection
    (a provider's subscription plan) speech and pictures follow the rule chat does: dictation,
    a reply you asked to hear, the image tool inside your own reply -- never a scheduled run
    (which uses the default, or has no image tool) and never a personal API key on `/v1`.
    A plan's media is counted and not priced.
  - **Costs and usage are recorded against the source that answered**, at its own price and
    in its own currency: `provider/model` for a connection's model, `stt/…`, `tts/…` and
    `comfyui/…` for the defaults as before.
  - **Where a chat's media goes is where its replies go, or the default.** A chat whose
    connection was deleted or disabled is placed by the rule its replies follow -- the first
    enabled connection that offers its model in the chat's own data group -- and by nothing
    looser; a model id that two connections share never decides it. A chat on a model you
    may no longer use, and a bare model id on `/v1` that two connections share, get the
    default.
  - **A default that has gone is shown as gone.** When the connection's model chosen as the
    default is deleted, disabled or unticked, Admin › Audio and Admin › Image generation show
    it as "(no longer available)" with a warning, and nothing is served by default until you
    choose again -- the endpoint or the ComfyUI is not quietly used in its place. Deleting a
    connection that is a default says so. The default serves chats in every data group.
  - **What a provider sends back is checked.** An answer of an unexpected shape, bytes that
    are not a picture, or a picture larger than an upload may be, are failures of that source:
    the default is tried, and nothing is stored or counted. A provider's error text never
    carries the connection's key. A long reply read aloud through Alibaba's API (600
    characters a request) is counted as far as it was read.
  - A reply read aloud by itself (autoplay) in a scheduled run's chat is not read by a plan's
    model: nobody's own turn is behind it.
  - `/v1/models` lists the defaults as it did (`stt`, `tts`, `image`); a connection's own
    media is not listed there, because a request does not choose it -- the chat's model does.
  - With a connection's image model the image tool takes `prompt`, `negative`, `width`,
    `height` and `seed`; workflows, checkpoints, the reviewer and its retries belong to the
    ComfyUI and apply only there.
- Alibaba Cloud Model Studio's QwenCloud addresses are in both types' region lists: the six
  regional hosts for pay-as-you-go, and the Token Plan's one host
  (`token-plan.maas.qwencloudapi.com`).

### Fixed

- Alibaba Cloud Model Studio under its newer international name: an address on `qwencloudapi.com` is known as the same service, and its Token Plan address (`token-plan.maas.qwencloudapi.com`, with no region in it) as a subscription plan whatever type the connection was saved under.

## 2.0.0-beta.14 — 2026-11-18

This release carries harness spec **3.9.0** (the model last used in a directory; Chat and
Agentic schedules; interactive-only models; permission rules set right), pinned from the
LLeMbas CLI's `v2.0.0-beta.12`.

### Added

- **A new agent chat starts on the model you last used in that folder.** A linked computer
  whose LLeMbas CLI carries spec 3.9.0 remembers, per directory, the model last used there --
  on the computer, and nowhere else: this server keeps no record of it. A new agent chat on a
  computer and a folder for which you chose no model now asks the computer (one short
  question, two seconds at most) and starts on that model if you still have it; otherwise on
  your default, as before -- also when the computer is away, older, or slow to answer. A model
  you choose is the chat's, whatever the folder remembers. On the web the model picker shows
  the folder's model as soon as the folder is chosen, and the directory dialog says "Last
  used here" for the folder you are in and names the model beside each folder that has one.
- **`/api/v2`: a device's directories, so an app need not ask for a typed path.**
  `GET /api/v2/devices/{id}/directories?path=` is the JSON twin of the web's directory dialog,
  behind the same door: the directory (`path`, `name`, `parent`, `accepted`, `reason`), the
  device's `roots`, its subdirectories as `entries` with whether a session may be opened in
  each, and `model` -- the model last used there, as one the person still has (`{id, name}`)
  or null. Without `path` it lists the device's places. Where there is no listing the answer
  is still 200, with `code` (`device_not_linked`, `cli_too_old`, `no_answer`, `refused`) and
  the sentence for it. `GET /api/v2/models?kind=agent&device=&directory=` adds `start`
  (`{model, from}`): the model a new agent chat there starts on when the app names none --
  what `POST /api/v2/chats` without a `model` then does. `GET /api/v2/devices` says
  `directory_model` for a device that remembers.
- **Schedules have two types: Chat and Agentic.** The form asks the type first. **Chat** runs
  on this server, like a chat, as schedules always have. **Agentic** belongs to one of your
  computers and one folder on it and runs there as an agent, with the agent's tools on that
  computer -- its files and its shell -- in the mode you choose, under the computer's own
  limits. Its fields are the computer, the folder (with the same directory dialog a new agent
  chat uses, or a typed path), the mode, how long an approval waits, and the model -- **the
  folder's usual model** unless you choose one: the model you last used in that folder on
  that computer, asked of the computer as each run starts, else your default. A run never
  changes the folder's model. A schedule that continues one conversation there keeps that
  conversation's model. The type is not a new setting: Agentic is a schedule with a computer
  (`runs_on`), Chat one without, so every existing schedule already has its type. The form
  says what happens when the computer is not linked at the time (the run waits, and is
  recorded as missed and told once its time has passed); the type is not offered while none
  of your computers accepts scheduled work, and says so. A schedule's page shows its type,
  computer, folder and model, and each run in its history says where it ran and on which
  model (and when that was the folder's usual one). `/api/v2`: a run carries `ran_on`
  (`{device, device_name, cwd, mode}` or null) and `model.reason` gains `directory`,
  `default` and `session`.

- **Two connection types for Alibaba Cloud Model Studio (Qwen and the models it resells):
  pay-as-you-go and a subscription plan (Token Plan, Coding Plan).** They are two types because
  they are two products whose keys and addresses do not cross: a key works only with the
  address of its own product and region. The connection form has a **Region** choice that
  fills the base URL -- Singapore, Beijing, Virginia and Hong Kong on the shared hosts,
  Frankfurt and Tokyo as the pattern of a workspace's own host, Token Plan and Coding Plan on
  theirs -- and the URL stays editable (a workspace host is the same path on another host; a
  pattern left with `{WorkspaceId}` in it is refused). It warns when the key does not look
  like one for the chosen type (a plan's key starts `sk-sp-`), for a typed key in the page
  and for the stored one on the server, without sending either anywhere. Detect recognises
  the hosts and keeps the address that was pasted. What the type carries: thinking is
  switched with the provider's top-level `enable_thinking` (a model marked *Can switch
  thinking off* is told *on* as well as *off*, because some of the provider's models think by
  default and some do not; an effort is `reasoning_effort` on the models given efforts);
  reasoning is read from `reasoning_content`; cached prompt tokens from
  `prompt_tokens_details.cached_tokens` and tokens written to an explicit cache from
  `cache_creation_input_tokens`, priced with the model's *Cached input* price and at 125 % of
  input. Models are listed from the endpoint's `/models`. Neither type has a balance to read
  with a model key and neither says what a reply cost, so no balance is shown and a
  pay-as-you-go cost is this instance's estimate from the model's prices. Not wired, on
  purpose: the provider's own web search (`enable_search`), its Responses API tools, its
  explicit cache markers (the automatic cache needs nothing) and a thinking budget.
- **A plan's replies are counted and never priced.** A subscription is not paid per token, so
  a model on a plan connection has no price fields and its replies carry tokens and no cost:
  a figure would be invented. Prices typed before the connection became a plan are kept.
- **A plan whose quota is used up says so.** The provider answers `429 insufficient_quota`
  and does not fall back to pay-as-you-go; the reply now ends with "The plan's quota is used
  up…" in the reader's language instead of a rate-limit line. Pay-as-you-go uses the same code
  for an ordinary rate limit, which stays one.
- **This server sends no scheduled or background work to a plan, and a personal API key is
  not served one.** A plan's terms allow interactive use only -- no automated service, batch
  script or scheduled background job -- and a key used for those can be suspended. What that
  covers, exactly: everything the server runs itself (below); and on `/v1`, where a request
  does not say what it is for, **any token that is not a linked device's is refused a plan's
  models** (403, with the same sentence; `/v1/models` does not list them for it) -- an API key
  is a script or a backend by nature, which is what the terms name. **A linked LLeMbas CLI is
  served**, as a person at a terminal, and is trusted to keep its own scheduled and background
  calls off such a model, which harness spec 3.9.0 has it do. Nothing polls a plan by itself
  either: the five-minute health round and the picker's load-state check skip such a
  connection, whose health is read when an administrator presses *Test & refresh*; and a
  reply cut off by a restart is not carried on by itself on a plan -- it stays marked
  interrupted for its person to continue. This is a property of the connection's type (and of a plan's
  host under any type, so the plan's Anthropic-shaped address is held to it too), and the
  form says so in one sentence. **Schedules:** the schedule form, Settings › Scheduled and
  Admin › Scheduling do not offer such a model; the web form, `/api/v2/schedules` and a
  model's own scheduling tool refuse it in words (where the same model id is also on a
  pay-as-you-go connection, the schedule gets that one); and a run whose model has since
  become interactive-only **fails and says why** -- on the server and on a linked computer,
  before anything is sent, never quietly on another model. A scheduled run's subagents and
  fallback models are the same run. **Background calls for a chat on a plan** go to the same
  model on a connection that is not interactive-only (in the chat's data group), else to the
  instance's default model when that is not interactive-only, else: the chat is named from its
  first words, and compacting is refused with the reason (the Compact button says it before
  it is pressed; automatic compaction is skipped, the reply goes on, and the chat is told
  once). A model that cannot take the summary -- a context window smaller than what must be
  sent, or no tools for a conversation with tool calls -- is passed over like one that is not
  there. A summary asked of another model is shaped for that model (its own thinking switch
  and effort) and counted and priced on it, not on the plan's. A picture a scheduled run
  makes is reviewed by the same model on another connection, or not reviewed. A person
  writing into a run's chat afterwards is a person: that turn is interactive. The search index is
  not built with an embedding model on such a connection. What a person starts in a chat --
  its replies, their tool calls, the subagents and teams it starts -- stays on the chat's
  model. `/v1/models` and `/api/v2/models` say `interactive_only: true` for such a model
  (sent only when true). These are harness spec 3.9.0's rules (`interactive.md`), which the
  LLeMbas CLI follows for what it sends itself; the two sentences a person reads are the
  spec's, word for word, and a subagent's own automatic compaction is judged by the
  subagent's model.

- **Two connections that serve the same model id can be told apart.** A plan and its
  pay-as-you-go twin offer the same ids, and a model was chosen by id alone -- the first in
  the administrator's order. The model picker now names such a model with its connection
  ("Name · Connection") and chooses it by its ref, `provider/model`, which names one row; a
  new chat, the in-chat switch and `?model=` take a ref as well as an id. A folder's remembered
  model is `provider/model` on the device, and a new agent chat there now starts on that
  connection rather than on another that serves the id. `/api/v2`: a model object carries
  `ref`, `provider` and `connection`; `start` carries `ref`; anything that takes a `model`
  takes a ref.

### Fixed

- An indexing that breaks off — the embedder failing, the task cancelled — no longer leaves the instance looking busy for ever, which kept an automatic update from ever finding it idle.
- **A scheduled run on a computer no longer runs on the default because the computer was slow
  to say which model its folder uses.** "Nothing is remembered there" is an answer; no answer
  is not, and the run now waits for the computer on its usual steps instead. A named model
  runs on the schedule's own connection, inside its data group; and a run's effort is again
  left to the computer to judge rather than dropped. A run the computer refuses carries the
  computer's reason (`error.reason` on `/api/v2`): for one, a schedule whose conversation is
  open in a terminal there fails saying so, and the next run goes ahead once it is closed.
- **Asking a computer something can no longer outlast its timeout.** The limit covered the
  wait for the answer but not the sending; a stalled link could hold a new chat's first
  message, the apps' model list and a scheduled run behind a two-second question.
- **A broad "allow" no longer makes an example file start asking** (harness spec 3.9.0,
  permission rules §2). After allowing `read` for everything, reading `.env.example` asked
  for approval although it never had before: the rule that asks about `*.env.*` counted as a
  floor even where the later rule for `*.env.example` narrows it again. A narrower rule that
  a later one narrows again is now set aside, as on the CLI -- and so is one that a later rule
  writes again (the same permission and pattern): a project's `read *.env: allow` after the
  defaults' `read *.env: ask` holds under a later broad allow as it does without one.
- **The viewer called a shown file's newest version "an older version".** A card of `show`
  names the version it showed; opened from the card, the viewer said "an older version" (and
  the file page offered "Back to the current one") even while that version was the file as it
  stands. It says so now only of a version that has been written over.
- **A reply asked for from the phone app is the phone assistant's, whichever button asked.**
  `/api/v2`'s edit, regenerate, continue and plan/execute routes now read `client` as create
  and send do (the body is optional; an app that sends none is unaffected). A chat written on
  the web and then regenerated, edited or continued from the phone was treated as a web chat
  and could be sent an HTML page the phone cannot draw.

### Security

- **With scripts allowed, a page can also make the browser open a connection.** Giving the
  sealed-pages test's listener a port for each kind of page showed a third thing a *scripted*
  page gets out under the pages' policy, beside the STUN request and the name lookup already
  known: a script that sends its own frame somewhere has Chromium open a TCP connection to
  that address before the framing page's `frame-src` refuses the navigation. Nothing is sent
  on it, but it is made, to an address of the page's choosing. Nothing changes for pages in
  answers, which run no script, and the test holds that they make no connection at all; it is
  one more reason they stay static, and it applies to an HTML file a person chooses to run
  (**Run page**), which is why that is never done without being asked. The test that failed
  once in a full run with "(a connection that said nothing)" was this connection, or a
  control's spare one, counted against the sealed pages because all three shared one port;
  each kind of page now has its own, and a connection is counted when it is made.

## 2.0.0-beta.13 — 2026-11-13

### Changed

- **HTML pages in answers: one switch is enough.** Turning on Admin › General › *HTML pages in
  answers (experimental)* now gives every chat pages, with nothing else to find. It used to
  take three switches in three places (the instance's, a tick on each model, a switch in each
  chat), and an instance with only the first on showed no page at all. The other two remain
  as ways out: Admin › General has **Which models may write pages** -- *All models* (the
  start) or *Only the models marked "Can write HTML pages"* -- and says how many models are
  offered pages now, with a link to where a model is marked; and a chat's switch starts
  **on**, to be switched off in the chat's settings. Where a chat cannot have pages although
  the instance has them on (a model that was not chosen, an agent chat), its settings show
  the switch held and say why. **An instance that already has the switch on gets pages
  without doing anything**; a chat in progress is told on its next message. The model's flag
  keeps the harness spec's meaning and `/v1/models` sends it as it is stored.
  **A scheduled task's report may now carry a page on any model** where the instance offers
  pages on all of them -- a run has no chat to switch, so the instance and the model decide.
  **Never where a page cannot be drawn**: a chat made or continued from the Android app is the
  phone assistant's from then on and has no pages (the model is told they are off if its
  prompt had them), and the CLI's sessions are agent chats. The desktop app draws pages and
  needs no update.
- **A model is told what a page is for** (harness spec **3.8.1**, vendored from the LLeMbas
  CLI's `dev` and pinned to its tag at release). With pages on, a model asked to "show" a chart
  would still write an HTML file and open it with `show`, because nothing said otherwise. The
  text it is given now says that something the person asks to see in the answer is written as
  a page -- and that a page is static, so anything that has to run (a calculator, a game,
  something that reacts to a click) is not a page: the model says so and shows a file instead,
  which you run in the reply.
- **A shown HTML file is drawn in the conversation.** When a model opens an HTML file with
  `show`, the web page now draws it in the reply, at that place and at the reply's width: a bar
  with the file's name and path, the page in a sealed frame under it, **Open in viewer** and
  **View source** beside it. It used to be a card that opened the file in a window beside the
  conversation. Other files (Markdown, code, text) keep a compact card that opens the viewer.
  The desktop app is unchanged.
  - **A still page is shown at once** -- one without scripts, forms or anything else that only
    works when it runs. It is served rebuilt, exactly as a page of an answer is: no script,
    nothing that names another host, a frame that allows nothing.
  - **A page with scripts waits for _Run page_.** A sealed frame keeps a page away from
    LLeMbas, but a page that runs scripts can still send out what is on it (the two ways the
    pages of answers are static for), so it is loaded when its person asks and not before. It
    then says how tall it is and the frame follows, between a least and a most, scrolling
    inside. A page run once is run again when the reply around it is redrawn; a new load asks
    again.

### Fixed

- **A shown file was sometimes not there when a chat was opened again.** Whether the viewer
  appeared depended on being there at the right moment: the card of a reply still being
  written had no **Open** and was counted as another card than the finished reply's, so the
  viewer opened only once the reply had ended, only on a wide screen, and never on a page
  opened later -- which showed a card and nothing else. The card can now be opened while the
  reply is written, a file opens beside the conversation when its card arrives, and an HTML
  file needs no viewer at all.
- **The `show` card was narrower than the rows around it.** It had a width of its own (the
  reading measure); it is now a block of the reply's column like a tool line, and so is a page
  drawn there. Measured in a browser at 1280 px and at 390 x 844.
- **The service worker kept pages it was never meant to.** Its last rule stored every `GET` it
  saw that was not under `/api/`, so a fragment fetched for somebody -- a file in the viewer, a
  chat's undo list -- was kept in the browser's cache and handed back from there the next time,
  before the server was asked. It now keeps what is under `/static/` and the offline page, and
  nothing with a person in it.

### Security

- **A page with scripts is no longer loaded without being asked for.** The viewer used to open
  by itself on a shown file, an HTML one included, scripts and all. Nothing loads such a page
  now but its person's click (**Run page**, or opening it in the viewer). The scripted sealed
  frame also carries `webrtc 'block'`, `X-DNS-Prefetch-Control: off` and a permissions policy,
  as a page of an answer does; neither is relied on, since a browser does not hold a page with
  scripts to them.

## 2.0.0-beta.12 — 2026-11-13

For 2.0.0-beta.12. The harness spec is **3.8.0** (reports; HTML pages; one rule for
permission layers), vendored from the LLeMbas CLI's `dev` and pinned to its tag at release.

### Added

- **Reports.** What a scheduled task finds is now a *report*: a titled document with a short
  summary, kept under **Reports** in the sidebar (with a count of the unread ones) instead of
  being the last message of a chat nobody opens. The list shows the unread first and filters
  by schedule; opening a report marks it read; **Reply** continues it as a conversation that
  stays with the report -- it is not one of your chats, and is not in the sidebar, the unread
  dots, search or the apps' chat lists. The model files a report with the new tool
  `report_write`, offered only in a schedule's own run.
- **Notify when**, on every schedule: **Every run** (a report each time), **When…** (a report
  only when a condition holds -- yours, in your words, or "something needs my attention" --
  and otherwise one line in the task's history), or **Never** (the history only). It replaces
  "Tell me"; "When it matters" becomes **When…** with the default condition, and nothing else
  about an existing schedule changes.
- **Scheduled** has its own entry in the sidebar, beside Reports. A task's history shows each
  run's line and a link to the report it left.
- **HTML pages in answers (experimental, off by default).** Where seeing answers better than
  reading -- a chart, a diagram, a table laid out with colour -- a model may add a small
  page to its answer, shown at that place in a sealed frame, with **Open larger** and
  **View source**. Three switches, all of which must be on: the instance's (Admin › General),
  the model's ("Can write HTML pages", on the model's page) and the chat's (in the chat's
  settings menu, shown only where the other two allow it). A scheduled run has no chat to
  switch, so a report may carry a page when the instance and the model allow it. Never for a
  subagent, the phone assistant or an agent chat. Switching it during a chat tells the model
  on the next message; the prompt is not made again.
  **A page is static, in every client: HTML, CSS and inline SVG, no script** (the harness
  spec says which elements and attributes a page may have, and the model is told). A sealed frame keeps a
  page from reaching LLeMbas either way, but with scripts a page could still *send*
  something out in two ways no web page's policy closes (a peer connection's STUN request,
  and a name looked up for a link hint), so scripts do not run and the page is rebuilt
  without anything that names another host. The page has no network at all, cannot open
  windows or navigate, and never sees a cookie. Wherever a reply is read as text -- search,
  titles, read-aloud, notifications, a report's summary -- a page is the one line
  `[page: Title]`. `/api/v2`: `html_pages` on a model; a text step that carries pages has
  `pages` (title, digest) and `text` (the step with each page as that line).
  A block is a page only in a reply written while pages were offered for it; in any other --
  an older reply, a subagent's turn -- it is the code block it is. A page is limited in size
  (512 KiB, 20,000 elements) and its CSS is kept only when it plainly fetches nothing.
  For an app: `GET /api/v2/pages/m|r/{id}/{digest}` gives the rebuilt page, and
  `GET/POST /api/v2/chats/{id}/html-pages` the chat's switch.
- `/api/v2`: `GET /reports` (`?unread=1`, `?schedule=<id>`), `GET /reports/{id}`,
  `POST /reports/{id}/read`, `DELETE /reports/{id}`, `POST /reports/{id}/reply`; a `reports`
  event on `GET /events` (the unread count and the newest unread report); `notify_when`,
  `notify_default` and `save_file` on a schedule; `report` and `note` on a run.

### Changed

- **A notification comes from a report, not from a run.** A run that left a report sends one
  notification with the report's title and summary; a run that left none sends nothing. On a
  lock screen it says only "New report". Failures are told as before. The push kind is
  `report` (it was `schedule` for a finished run); `schedule_failed` is unchanged.
- **"A file in your reports folder" is now a checkbox**, "Also save each report as a file":
  the report is under Reports either way. Schedules that had it keep saving the file.
- **Removing a schedule removes the chats its runs worked in.** They used to be kept and
  turned into ordinary chats, which filled the list of chats with the leftovers of removed
  schedules. Its reports stay, each with the conversation that continued it. A schedule that
  ran in a chat of your own never owned that chat and leaves it alone. (`keep_chat` on
  `DELETE /api/v2/schedules/{id}` is accepted and ignored.)
- A new run is told what the last *report* said, not what a quiet run answered.
- A scheduled run on a linked computer whose LLeMbas CLI is older than reports is told what
  it was told before, and its answer is filed by the server where every run reports.
- **One rule for which permission rule decides** (harness spec 3.8.0, the same in the LLeMbas
  CLI). Rules are read in layers -- the defaults, your own, a project's, then those made
  while a session runs -- and the last one that matches is the candidate; but a rule made
  later and more broadly **no longer unlocks a narrower one that was written to ask or
  deny**. On the server this changes one thing: when a main agent allows a subagent
  something broad (every read, every `git` command), a default rule for a narrower case
  (`.env` files, `git push`) still asks -- to allow the narrow thing, it is named. The
  administrator's allow list and always-ask list, and a chat's "always allow" answers, decide
  as they did: an always-ask entry wins over any allow. Hand-written rules in a project's
  configuration are the CLI's; its changelog says what changes there.
  In a pattern a main agent grants a subagent, `?` now stands for any one character, as it
  does in every other rule (it was read literally there).
- `[SILENT]` is retired: no run is told about it. A model that still answers it leaves no
  report.

### Fixed

- **Runs on a linked computer no longer fill the Agents list.** Each run's agent chat is
  marked as a schedule's and stays out of the sidebar, the unread dots, search, the apps'
  lists and the generic "something new" notification.
- **Search by meaning no longer returns a schedule's runs** as past chats: run chats and a
  report's conversation are not indexed.
- Clearing old runs never removes a report or the conversation that continued one.
- Removing a schedule while one of its runs is going stops that run first; a report it had
  already filed is kept and told.

## 2.0.0-beta.11 — 2026-11-12

For 2.0.0-beta.11. The harness spec is **3.7.0** (one display in every client; Python's three
answers), vendored from the LLeMbas CLI's `dev` and pinned to its tag at release.

### Changed

- **Where a new agent chat runs is a slim bar above the message box**, not inside it:
  computer · folder · mode, three chips of one kind on one line, each opening its list upward.
  Where the bar is narrow -- a phone, or a window with the sidebar and a panel open -- the
  three fold into one chip ("computer · folder · mode") that opens them as a short list.
  Long names are cut with an ellipsis, never by the edge of a box. Checked in a browser at
  1920, 1280, 1024, 800 and 390 px with a long computer name and a long path. LLeMbas
  Desktop draws the same bar.
- **A tool call looks the same in every client** (harness spec 3.7.0). It has one short title
  -- what the call does before where it does it: a search by its pattern, a command by its
  first line -- the same in the reply, in the progress line and in the apps. Its card says
  which of four states it is in: **running** (a call under way used to be only a word in the
  progress line), done, failed, or **not run** when it was refused; a finished call says how
  long it took (`8.4s`, `1m 05s`). `exit` is shown only when it is not 0.
- **A reply that did not finish says how it ended, in one line that stays on it**:
  "Stopped: by you", "Stopped: step limit", "Stopped: budget", "Failed: …". The whole of a
  longer error is behind **Details** under it. It replaces the error box and the "cut short"
  note, and it is the same line when the chat is opened again
  -- the reason is now stored with the reply (replies stopped before this say "Stopped").

### Fixed

- **A finished reply no longer keeps "Writing" while the chat is being named.** The first reply
  of a new chat was held open until a second request -- the model naming the chat -- had come
  back: seconds on a reasoning model, and queued behind the reply on a server with one slot.
  The reply now ends as soon as it is saved, with the chat named from the prompt; the model's
  name follows within a time limit (20 s) and replaces it in the heading and the sidebar. In
  `/api/v2` the stream's `done` frame carries `chat.title_pending`, and one `title` frame
  follows before `close` when the name is ready; an app never waits for it. Measured with a
  title that takes 3 s: from the last token to `done`, 3.06 s before and 0.16 s after.
- **Finishing a reply no longer holds up everybody else's.** Writing the finished reply to the
  database and rendering its final bubble (Markdown and syntax highlighting) run in a thread
  instead of on the server's one event loop.
- **An edit's `+N −M` counted the file header of some patches as a change** -- one line added
  and one removed that nobody wrote, for a patch whose header has no `a/` and `b/` (as the
  LLeMbas CLI writes them). The lines are counted by the diff's hunks now.
- A device's approval card names the tool that asks (it was guessed from the command), and
  offers "Always allow" only where the device does. A call a device refused is shown as not
  run rather than as failed.
- **Python in the browser no longer answers "no open browser page is attached" for a page
  that is there.** Four different things got that one answer. Now: the tool waits up to 20
  seconds for the chat's page to appear (the first message of a new chat started its reply
  while the browser was still on its way to the page); a page waiting for calls counts as
  alive, and a background tab whose timers the browser slows is no longer forgotten after a
  minute; a page restored with Back attaches again; a call the newest page does not take
  within a few seconds goes to the chat's next open page; and the model is told which of
  three things happened -- no page of the chat is open, a page is open but did not answer, or
  the run took too long -- in the harness spec's words (3.7.0; the same words from the code
  until that spec is pinned).
- **Terminals are no longer used up and stuck.** A shell kept running for half an hour after
  its panel was closed, a person may have three, and there was no way to end one -- so
  looking at a few folders on the new-chat screen left no terminal to open anywhere. Now:
  the panel has **End shell**; when the limit is reached, the message lists your open shells
  (computer, folder, how long) with **End** beside each; a shell opened before its chat
  exists ends shortly after its panel goes, unless the first message makes the chat that
  keeps it; and changing folder on the new-chat screen no longer leaves the previous
  folder's shell behind.
- **The Terminal button says why it cannot open a shell** instead of not being there: a
  device that is not linked right now, or one that does not open terminals -- with how to
  switch that on (LLeMbas Desktop's settings, or the CLI's `remote.terminal`). It becomes
  usable by itself when the device links, without reloading the page.
- **A terminal whose connection dropped comes back by itself** (the device's link, or a
  restart of the server), trying again with longer waits, and has a **Reconnect** button.
  When what comes back is a new shell, it says so in one line.
- **Ctrl+Shift+C and V in the terminal on a page served over plain http** did nothing and
  said nothing. Copy falls back to the page's own copy, and paste is left to the browser's.
  A panel narrower than twenty columns keeps twenty and scrolls sideways.
- A shell opened before its chat is taken over by the chat when the folder was written
  another way (`/srv/app/` and `/srv/app`).
- **A long reply no longer gets slower to draw the longer it gets.** While a reply was being
  written, every update re-sent everything written so far in the current step, and the browser
  parsed and laid it all out again, ten times a second; each time a step ended, every finished
  step of the reply was sent and rebuilt again. Finished paragraphs and finished steps are now
  sent once and added to the page; only the paragraph being written is replaced. A long code
  block still being written is sent in parts, drawn as one block.
- **A long chat opens and types as fast as a short one.** The chat page drew every message of
  the chat -- three hundred bubbles were twelve thousand elements, each rendered again at every
  load and restyled at every keystroke. It now draws the newest 50; **Earlier messages** at the
  top brings the 50 before them, by itself as you scroll up to it (your place is kept) or by a
  press. Finished replies off the screen are not laid out until they come near. A search hit
  inside a chat now opens the chat on the message that matched, drawn with everything after
  it. One thing changes: the browser's own find-in-page finds only what the page has loaded;
  the search box finds the rest.
- **Typing in the composer** measures the box and repaints its highlighting once per frame
  instead of at every key, and no longer searches the whole page for the composer, the reply
  being written and the Send button at each one.
- **The page does less on every update of a reply and on every background poll**: the handlers
  that looked through the whole transcript after each one (section toggles, opened blocks, the
  composer's highlighting, the progress line, the folds of the activity panel) now run only
  for a change that concerns them.
- **Opening a long chat, and the search index catching up, no longer hold everybody else's
  replies.** The chat page is rendered in a thread, and the index worker reads, cuts and
  writes in threads: with no embedding model a whole indexing pass -- every message of a long
  chat, after each start -- ran as one uninterrupted stretch of the server's event loop (over
  two seconds in the measure script), and the page render held it for up to a second.
- **A long code block with no language named** is no longer scored against every language at
  its full length each time its chat is opened: the language is guessed from its opening,
  once. A block above 200 kB is shown without colours.

### Added

- **`/api/v2`: the composer's `/` and `@` menus**, for LLeMbas Desktop:
  `GET /devices/{id}/commands` and `GET /devices/{id}/files` (a linked device's commands and
  project files), `GET /mentions` (the chat's earlier attachments, files of the tree the chat
  can read, a URL) and `POST /attachments/from` (attach a copy of an earlier attachment, a
  file of the tree, or a web page's text). The same code and the same access rules as the
  page's own menus (`services/menus.py`).
- **`/api/v2`: an app can be the page Python runs in.** `POST /chats/{id}/page/announce`
  and `/withdraw`, `GET /chats/{id}/page/take` and `POST /chats/{id}/page/answer` -- the page's
  own protocol on the same registry -- and the Pyodide files at
  `GET /pyodide/{version}/{name}`. `GET /me` carries `python`: whether it is switched on,
  the version, and the files with their SHA-256 and sizes. A chat open only in an app had no
  way to run Python at all.
- **`/api/v2`: `GET /terminals`** (the caller's open shells) and
  **`POST /terminals/{id}/end`**; the terminal socket's `ready` frame carries `id` and
  `resumed`, and its refusal at the limit carries `shells`. Each device of `GET /devices`
  says why it opens no terminal (`terminal_reason`, `terminal_hint`).
- **`/api/v2` for one display** (harness spec 3.7.0): each tool call carries `ms` and, in
  `block`, `state` (running, done, failed, denied), `duration` and `label`; the stream's
  `tail` carries `calls`, the calls running now; a message carries `end` -- `{phase, reason,
  text}` for a reply that was stopped or failed, with the stored reason; an approval's item
  says whether "always allow" is offered (`always`).
- `GET /api/v2/apps`: an app's entry may carry the other builds of its release
  (`notifications`, `fdroid`: `{url, sha256}`), for the Android app's updater.
- `scripts/perf_measure.py`: the chat page and the end of a reply, measured in a headless
  browser against a 300-message chat (typing, long tasks while a reply streams, last token to
  `done` on both streams, how long the server's event loop was held).

## 2.0.0-beta.10 — 2026-11-10

The harness spec is **3.6.0** (phone actions), pinned from LLeMbas CLI v2.0.0-beta.8. It recommends LLeMbas
Desktop 1.0.0-beta.8 and LLeMbas for Android 1.0.0-beta.7.

### Changed

- **The chat's controls are one toolbar at the top right of the chat**, as in LLeMbas Desktop:
  the mode (Normal/Plan, or an agent chat's approval mode), the model, Effort and Subagents,
  Terminal, Tools and skills (the chat's settings panel), Activity and the inspector, in that order.
  When the header is narrow -- a phone, or a window with the sidebar and a panel open -- they fold
  behind one **Chat settings** button, which opens them as a row under the header, with their
  names. The composer keeps the message: the text, Attach, Dictate, **Draw a picture** and
  Send/Stop. Checked in a browser at 1920, 1280, 1024, 800 and 390 px with a long model name,
  attachments and every control drawn: nothing is cut off and everything can be pressed.
- **Where a new agent chat runs is a row of its own** above the composer's buttons (the computer,
  the directory, the approval mode), and it wraps. It used to share the buttons' line and scroll
  sideways with its scrollbar hidden, so on a phone the mode was cut off out of sight.

### Added

- **Phone actions** (harness spec 3.6.0, vendored from the LLeMbas CLI's `dev`). A chat written
  from the LLeMbas app on a phone may ask the phone to do something: an alarm or a timer, a calendar
  event, an SMS or email draft, the dialer, a route (start one, add a stop, search nearby, stop),
  an app or an address, media, the torch, a settings panel, an automation (`phone_action`). The
  app says it can with each message it sends (`client: ["phone_actions"]` on `POST /api/v2/chats`
  and `/messages`); the tool is offered from then on in that chat, and reaches the phone only while
  the message being answered is the phone's. The call waits on a `phone_action` card in the
  stream's `ask` frame -- the action checked and only its own fields -- and the app answers it on
  the interactions route with `{"result": {"status": "done" | "declined" | "failed",
  "message"}}`, which is the call's result; no answer in five minutes is said so. The page shows
  the card as "confirm it on your phone" with Decline. Fixture: new `event_ask_phone.json`.
- **Draw a picture, in the composer.** A switch for one message: pressed, the reply to the next
  message is a picture drawn from it (the same as `/image`); it lets go once the message is sent.
  Shown where this server draws pictures for the person. The first message of a new chat may be
  one too (`POST /api/chats/start` takes `force_tool`).

### Fixed

- **Rename stayed reachable only while the chat's name was short.** The button sat after the name
  inside the heading's clipped box, so a long name pushed it out of reach; the name now truncates
  beside it.

## 2.0.0-beta.9 — 2026-11-10

The harness spec is **3.5.0** (scheduled work on a linked computer), pinned from LLeMbas CLI
v2.0.0-beta.7. It recommends LLeMbas Desktop 1.0.0-beta.7 and LLeMbas for Android 1.0.0-beta.6.

### Added

- **Loading the model, and how far the prompt has been read.** A reply on a self-hosted server now
  asks it how far it has read the prompt (llama.cpp's `return_progress`) and shows "Reading the
  prompt: 1,200 / 8,000 tokens (15%)"; a server that refuses the field is asked once and then left
  alone. While a one-model server (llama-swap) is still loading the model the reply needs, the reply
  says "Loading {model}" -- only when that server says so, from its list of running models or its
  loading banner, never guessed from a slow answer. The banner is no longer kept as the reply's
  thinking.
- **A prompt queued behind a reply says so.** On `/api/v2` a message typed while a reply is being
  written carries `progress` `{"phase": "queued", "since", "ahead"}` -- `ahead` counts the reply
  running and the prompts queued before it; every other message has `progress: null`. Fixtures:
  new `message_queued.json`; `message_user.json` gains `progress`.
- **A scheduled result says what it found.** The notification carries the task's name and the
  result's first lines for an unlocked phone or a desktop, and a public version for the lock screen
  (the name and "Finished" or "Failed", nothing the run wrote); its actions are Open and Run again
  (and Pause on a failure), labelled in the person's language. One notification, every channel: web
  push shows it and runs Run again from the notification, UnifiedPush carries it encrypted end to
  end, and on `/api/v2` every run has `notification` (null when nobody was told), so an app
  following the `schedules` event shows the same. Fixtures: new `push_schedule.json`,
  `push_schedule_failed.json`; `schedule*.json` and `event_schedules.json` gain `notification`.
- **Monitor mode: run only when a page changed.** A schedule may watch a web address ("Only when
  this page changes" in the form, `watch` on `/api/v2`, `watch_url` in the model's scheduling
  tools). Each run fetches it first -- on the server, through the same private-address guard as
  web fetching, every redirect checked, at most 256 KB and 30 seconds -- and when it is byte for
  byte what the last look saw the run is recorded **Unchanged**: no model runs and nobody is
  told. When it changed (and on the first look) the run is told what changed and what is there
  now, as data. A look that fails fails the run and never counts as a change. Fixtures: new
  `schedule_watching.json`; schedules and runs gain `watch` (null when nothing is watched).
- **A schedule may run on a linked computer** (spec 3.5.0). "Where it runs" in the schedule's form
  (`runs_on` on `/api/v2`, `computer` in the model's scheduling tools) picks one of your linked
  computers, a folder there and a mode; each run is then an agent chat on that computer. The
  computer must allow it -- "Accept scheduled work" in its LLeMbas CLI, off by default -- and the
  form offers only one that does. The mode is Edit unless Auto is chosen on that schedule (never
  Plan), and the computer may lower it. An approval the run needs comes to the phone as a card and
  waits the schedule's wait (30 minutes by default), then counts as denied and the run goes on. A
  computer that is not linked when the run is due is waited for like a busy model, and the run is
  **missed** when its window closes; one that does not accept scheduled work fails the run with
  its own words, not retried. A schedule run there may also **watch a command's output** ("Only
  when this command's output changes"): the computer runs it in the folder first, under the
  schedule's mode, and refuses one that would need approval; the same output is **Unchanged**, as
  for a page. The CLI's `/schedule` reaches the schedule routes of `/api/v2` with its device token
  (`runs_on.device: "this"`); nothing else of `/api/v2` accepts it. `GET /api/v2/devices` says
  `scheduled` and `max_mode` for each linked computer. Fixtures: new `schedule_on_device.json`;
  schedules gain `runs_on` (null on the server); `watch` gains `url` or `command` and `timeout_s`
  (`target` is kept).
- **The server says which app release goes with it.** `GET /api/v2/apps` names the Android and
  Desktop release this server recommends (`version`, `tag`, `channel`, the release `page`), from
  `app_releases.json`, moved with every release, so an app offers an update its server's `/api/v2`
  speaks. A beta server may recommend a beta app (or a newer stable); a stable server never names
  a beta. Fixtures: new `apps.json`, `apps_stable.json`.
- **A new chat from an app may start with a picture.** `POST /api/v2/chats` takes `force_tool`
  (`image_generate`, the same allow-list as `POST /chats/{id}/messages`), so "Generate images"
  works on the first message too, not only in a chat that already exists.
- **Pinned chats.** A pin on each chat's row in the sidebar puts it in a **Pinned chats** section
  above `[ CHATS ]` (wherever it is filed) and takes it out again; on `/api/v2`, `PATCH
  /chats/{id}` takes `pinned`. The column was read for the sidebar's order but nothing ever set it.
- **`/api/v2` catches up with the web**, so the apps can: chat folders made, renamed, nested and
  deleted (`POST/PATCH/DELETE /folders`; a chat moves with `PATCH /chats/{id}` `folder_id`);
  `GET /search` over chats, files and memories (the search page's stores; snippets as plain text
  with the matched ranges); `GET/POST/PATCH/DELETE /memories`; the library's writes (`POST
  /files/upload`, `/files/mkdir`, `/files/rename`, `/files/move`, `DELETE /files`, to the trash);
  a chat's tool and skill switches, web search among them (`GET/POST /chats/{id}/scope`) and
  `POST /chats/{id}/allow/clear`; `PATCH /me` with `language` and `theme`, and `GET /me` gains
  `scopes`, `languages`, `themes` and `language_setting`. Voice and images stay on `/v1` (they
  need the `models` scope, which the apps ask for at sign-in beside `app`). Fixtures: new
  `folder.json`, `folders.json`, `search.json`, `memories.json`, `memory.json`, `scope.json`;
  `me.json` gains the four fields.
- **`team_add` under a sub-manager says where the report goes** (spec 3.5.0): "Added db (owns a
  part) under api: … Its report goes to api when it finishes", instead of "comes to you".

## 2.0.0-beta.8 — 2026-11-10

The harness spec is **3.4.0** (progress phases; subagents v2), pinned from LLeMbas CLI
v2.0.0-beta.6.

### Added

- **What a reply is doing, the same in every app.** Beside the status line, every reply now says its
  phase in one fixed set of words -- queued, waiting for a model (which, and why), loading the
  model, reading the prompt (how far, where the model's server says), thinking, writing (tokens a
  second), running a tool (which, and what), waiting for you (an approval, a question, the plan),
  waiting for subagents, compacting, retrying, stopped (by you, or at a limit), failed -- with how
  long it has lasted, ticking. The page draws it in your language; an agent chat shows its
  computer's phase (from LLeMbas CLI 2.0.0-beta.6), or one read off what the computer reports. A
  scheduled run waiting for a free model says which model and why.
- **Subagents as a tree the main agent builds** (harness spec 3.4.0, in chats on this server). The
  chat's own agent is the main agent: it alone adds, assigns, replaces and stops subagents, gives
  each a name, a position and a parent (itself, or a sub-manager it placed, which directs but does
  not add), and a mode no looser than the parent's -- stricter with request options, which the
  subagent asks the main agent for and the main agent decides. Min above 1 opens Min − 1 slots from
  the start. Every subagent knows who it is (`team_whoami`), keeps findings (`team_findings`), ends
  with its report (`team_finish`), and when its context fills it is paused, given one last turn to
  save what it found, and ends; its parent is told, and the main agent can replace it
  (`team_replace`) with the same name and position, briefed with its findings. Ended subagents stay
  in the tree with their findings, and their conversations are kept as long as the chat.
- **Subagents in agent chats.** An agent chat's Subagents setting (Min and Max) now means something:
  it goes to the computer with every message (LLeMbas CLI 2.0.0-beta.6 runs the subagents there,
  on your models), and a change between messages is sent at once. The computer's tree of subagents
  comes back and is kept with the chat; when a subagent needs something nobody in the tree may
  allow, the approval card says which subagent asks. A computer whose LLeMbas CLI does not run
  subagents is said beside the setting. The new-chat screen's setting for an agent chat is used.
- **`/api/v2`: the subagent tree.** The stream sends `tree` (`{tree}`, harness spec 3.4.0
  `subagents.md` §12) when it changes; an approval item carries `subagent` (`{id, name, position}`
  or null); an agent chat's `subagents.offered` is true where subagents are allowed. Fixtures: new
  `event_tree.json`; `event_ask.json` and `chat_agent.json` changed.
- **The activity panel draws the subagent tree.** The main agent at the root and every subagent
  under its parent: its state, name, id and position, what it is doing now (the phase, ticking),
  its context use, model, mode, messages and findings, and the last message to or from it; open
  any subagent's conversation (read-only, live or after it ended) or its findings, or stop it and
  those under it. Ended subagents are listed after, with how they ended. An agent chat's tree is
  its computer's, as last sent.
- **`/api/v2/models?kind=agent&device=`**: for a new agent chat, every model's `subagents` is the
  agent chat's fact (offered where the instance and the person allow subagents -- what the web's
  new-chat slider reads), and `agent_subagents {offered, device_runs}` says it once, `device_runs`
  being whether that device lists `agents` and `tree` (null while it is not linked). Fixture: new
  `models_agent.json`.
- **`/api/v2`: reading a subagent.** `GET /api/v2/chats/{chat}/tree` (the tree and the room,
  `live` false when an agent chat's device is away and the kept tree is sent),
  `GET .../subagents/{id}/transcript` (its conversation, read-only, live or after it ended),
  `GET .../subagents/{id}/findings`, and `POST .../subagents/{id}/stop` -- the same for a chat's own
  subagents and an agent chat's (asked of its device; 409 while the device is not linked). A chat's
  stream sends its own tree as it changes too. Fixtures: new `tree.json`, `subagent_transcript.json`,
  `subagent_findings.json`.
- **`/api/v2`: `me` has a contract fixture** (`me.json`): the account, `language`, `theme`,
  `default_model`, `permissions` and `services`, as the apps read them; the shape is unchanged.
- **`/api/v2`: `progress`** (harness spec 3.4.0, `progress.md`). The stream's `status` frame is
  `{text, progress}` -- the phase object `{phase, since, ...}` or null, sent when it changes (its
  data at most four times a second); a schedule's run carries `progress` too. Fixtures:
  `event_status.json` (changed), new `event_status_person.json`, `event_status_stopped.json`,
  `event_status_idle.json`; `schedule*.json` and `event_schedules.json` gain `progress`.

- **The Terminal before the first message.** On a new agent chat, the Terminal opens as soon as the
  computer and the folder are chosen -- before anything is sent -- on a device that opens terminals
  for you. The message that starts the chat there takes that shell over, with what it has printed,
  so the chat's Terminal is the same shell. Choosing another computer or folder opens the shell
  there instead, and the one left behind is closed.
- **`/api/v2`: the terminal, for the apps.** `/api/v2/chats/{chat}/terminal/ws` is an agent chat's
  shell (the same one its page opens), and `/api/v2/devices/{device}/terminal/ws?directory=` is one
  before the chat exists, which the chat takes over. Both take the app's token in the handshake's
  header; frames are the page's. `GET /api/v2/devices` says `terminal` for each device: whether a
  Terminal can be offered on it.

- **`scripts/smoke_live.py`**: a post-deploy check of a running instance -- healthz, its version, the
  token's models, one short temporary chat on a model you name whose stream must carry `status`
  with `progress` and end in `done`, then that chat deleted. The token comes from an environment
  variable and is never printed; nothing else is changed.

### Fixed

- **A command corrected on an agent chat's approval card ran as the model wrote it.** The edit never
  reached the device -- from the page or from the apps -- so Allow ran the original command. It runs
  what is in the box now.
- **`/api/v2` described a device's approval wrongly in its contract.** An approval's `title` is the
  heading ("Run a command") and its `detail` is the command -- what an `editable` item lets you
  correct; the contract's example had them the other way round, and the apps followed it. An
  approval also no longer claims to take a free-text answer (`free_text` is false).
- **`/api/v2`'s chat list no longer says "no subagents"** for every chat it lists. It did not work it
  out there; it says `null` now, and a chat's own `subagents` (opening it) is the answer.

## 2.0.0-beta.7 — 2026-11-09

The harness spec is **3.3.0**, pinned to LLeMbas CLI v2.0.0-beta.5.

### Changed

- **Subagents, not helpers.** Everything a model sends to work for it -- a `task` subagent, in the
  foreground or in the background, and a team's member -- is a *subagent* everywhere you read it:
  the chat, the activity panel, Settings, the admin pages, the permissions, and what the models
  themselves are told.
- **A subagent runs on the chat's own model** unless you name another model in the chat -- its id,
  its name, or connection/model, in your own words. There is no setting for a subagent's model, and
  a model that tries to pick one you did not name is told to use the chat's own.
- **Only the logical limits.** The chat's own model serves its subagents when it can answer two
  requests at once (or has no stated limit). A model that serves one request at a time cannot be
  its own subagent: you name another model, on another server, and nothing is picked for you.
  Another model on the same one-model-at-a-time server as the chat's is refused, because loading
  it would unload the chat's model.
- **The Subagents setting** is offered whenever some model could serve -- the chat's own, or another
  off its one-model server -- and says so beside it when only a model you name could.
- **Subagents is one slider with two handles, Min and Max**, from 1 to the instance's cap, in the
  chat's settings and as your default in Settings -- not two number fields called fewest and most.
  The numbers count the chat's own agent: **1 is the agent alone, with no subagents**, and Max 4 is
  the agent and up to three. The schedule form's Subagents field and the admin cap say the same.

### Added

- **The activity panel, as a side panel should be.** Context shows the share used, tokens against
  the window, a bar by category, the categories with tokens and share, how far it is to automatic
  compaction, and a **Compact** button. Background tasks lists every running subagent, team member
  and background command with its elapsed time and a stop button, each opening to its latest step,
  what it is writing and its whole conversation; what one started is folded under it ("Tasks: N"),
  and the finished ones are folded at the end. The room and the plan follow. On a phone it is a
  full-height sheet.
- **`/api/v2`**: a chat says whether it offers subagents, whether they need a model you name, and
  the instance's cap (`subagents`); so does every model before a chat exists (`/models`); the
  activity's context says how far automatic compaction is and whether Compact can run now
  (`until_compact`, `auto_compact`, `compactable`); and `POST /api/v2/chats/{chat}/compact`.

## 2.0.0-beta.6 — 2026-11-09

The harness spec is still **3.2.0** (LLeMbas CLI v2.0.0-beta.3).

### Added

- **Scheduled work keeps a history.** Every run is recorded: when it was due and when it ran (on
  time, late or caught up, and how many runs were missed), whether it found something, found nothing
  new, waited, was skipped or failed and why, which model ran it and why that one, what it cost, and
  where its result is. Records are kept 90 days by default (Admin → Scheduling).
- **Models for scheduled work.** Admin → Scheduling lists the chat models to tick and order; a
  person can narrow that list under Settings → Scheduled. A run takes its schedule's own model when
  it is free, else the first free one in order: a hosted model is free, a model with a request slot
  nobody is using is free, and a model on a server that holds one model at a time is free only when
  nothing is being answered there -- a run never pushes out a model that is answering someone. When
  none is free the run waits, tries again at 2, 5, 10 and 15 minutes and then every 15, and is
  skipped once it is too late to be worth running.
- **Each run in a fresh chat, or one chat that keeps growing**, per schedule. A fresh run is told
  what the previous run found.
- **Notifications when it matters.** Per schedule: every run, when it matters (the default for
  anything that repeats), or never. A run with nothing new answers so and is recorded without a
  notification. Failures are told the first time, then at most once every six hours for the same
  error, and after three in a row the notification asks whether to pause it, with a Pause action.
  The same decision drives the browser's notifications and the phone's (UnifiedPush); neither
  carries anything the run wrote, and tapping one opens that run.
- **Missed runs.** A run late by up to half its period (between 2 minutes and 2 hours, or the
  schedule's own setting) still runs; past that, one catch-up run or none, per schedule.
- **Safe retries.** A run whose model's server was never reached is tried again at 5, 15 and 30
  minutes; a rate limit holds until the time it names; a real failure is not retried. A run that
  writes nothing for 10 minutes is stopped, instead of being waited on for an hour.
- **Run settings per schedule**: the model, thinking, team size where the model offers it, and the
  tools a run may use (a safe set by default). A run is never offered the scheduling tools.
- **The place in the month**: the second Monday, the last Friday, the last day of the month.
- **The next five runs** are shown in every schedule form before saving, with the rule in words.
- **The Scheduled list** shows each schedule's next run and last status, with a switch to pause and
  resume it. **A schedule's page** shows when it runs, how, and its history, with Run now and Edit.
- **The model's scheduling tools** take the notify setting, fresh or continuing and the model, and
  `schedule_list` shows each schedule's last status and next runs.
- **`/api/v2`**: `/schedules` (list, create, get, change, delete, pause, resume, run), `compile`
  (words to a rule and its next runs), `preview`, `runs` (paged) and one run, `/schedules/models`
  (read and narrow), and a `schedules` event on `GET /events`.

### Fixed

- **Choosing a fallback model adds it.** The model page's fallback list needed a separate Add button
  after choosing; choosing and pressing Save dropped the choice without a word. Now the choice goes
  straight into the list, and Save keeps it.
- **An embedding model is no longer offered as a chat model.** Switched on for search and memory, it
  showed in the model picker, the new chat's default and the command palette; it is still served at
  `/v1/embeddings` and used by the index.
- **Test & refresh and Check balance on a connection no longer turn the page into an unstyled
  copy of the connection.** The button's request was sent as a save of the whole page, because the
  form's in-place header reached the buttons inside it (htmx merges headers from every parent);
  the header now goes only on a request the form sends itself. The fix in 2.0.0-beta.2 covered
  everything but the header.

## 2.0.0-beta.5 — 2026-11-09

The harness spec is **3.2.0**, pinned to LLeMbas CLI v2.0.0-beta.3.

### Added

- **Teams: agents that work together** (harness spec 3.2.0). A chat's agent can add **members**:
  background agents that each own a part of the work, briefed by it and run in parallel, while it
  leads them -- plans, splits the work, coordinates and reviews. Members message each other and
  their manager in the team's **room** (to one by name, to several, or to all); a member's final
  reply is its report to its manager, which wakes it. A member may lead an area with members of its
  own, so a team can grow from a few agents side by side into a tree. An agent that leads a team
  does not do the work itself: its calls that change things answer that it should give them to a
  member, and its reading tools stay for review.
- **Agents, fewest and most, in the chat settings** beside the effort: how many agents a chat's team
  may have, its own agent included (1 to 4 by default; up to an instance cap of 32, set under
  Admin → Agents). Your default for new chats is under Settings. Offered where subagents are on and
  the chat's model serves at least two requests at once; with the most at 1 there is no team and no
  helper. Changing it during a chat is told to the agent with your next message. Members beyond
  what the model serves at once wait for a free slot and start in turn.
- **The activity panel** beside a chat: what is in its context, by category, against the model's
  window; the files the chat and its agents wrote, with lines added and removed; every background
  agent -- a team's members as a tree, helpers and commands -- with what it was asked to do, its
  state, how long it has run, its model, its latest step and what it is writing, a button to read
  its whole conversation and one to stop it; the team's room; and the plan. The strip above the
  message box sums them up ("3 agents working · 1 queued") and opens the panel; on a phone the
  panel fills the screen.
- **`/api/v2`**: a chat's `agents` setting; `GET /chats/{chat}/activity` (everything the panel
  shows, with a `version`), `GET /chats/{chat}/activity/events` (an event whenever it changes),
  `GET /chats/{chat}/agents/{kind}/{id}` (one agent and its conversation) and
  `POST /chats/{chat}/agents/{kind}/{id}/stop`; `GET /chats/{chat}/team` and
  `POST /chats/{chat}/team/{name}/stop`.
- **Thinking can really be switched off.** A model's page has **Can switch thinking off**, for
  models whose server stops thinking when asked (Qwen3 and Nemotron 3 on llama.cpp, vLLM or
  SGLang). Only such a model offers *off*, and *off* now sends exactly that request and no effort.
  It used to send nothing, which on these models meant thinking at their server's default.
- **The chat settings menu shows only what the model offers.** A model with one level has no
  effort control; a model offering off and one effort gets a **Think before answering** switch;
  more levels keep the slider. Where the menu would hold nothing, the button opens the chat
  settings panel directly. Switching a chat's model redraws the menu for the new model. Your
  per-model default in Settings offers the same levels.
- **Requests at once** on a model's page (empty: no limit) replaces "Serves one request at a
  time"; 1 means the same. `/v1/models` reports it as `capacity.parallel`, with `thinking_switch`,
  `levels` and the start `effort`.
- **For the apps:** `/api/v2/models` gives each model's levels, start level and control, whether
  thinking can be switched off, its requests at once and a picture URL readable with the app's
  token; an agent chat says its `device_session_id`, so it can be continued in a terminal.

### Changed

- **A chat started without choosing a level starts at the model's start level** -- its own
  default, else medium where offered, else its first effort -- and a level a model does not offer
  (an *off* from before, or one another model took) is read as that start level.
- **A reply's thinking goes back to the model during its turn.** Between tool calls, and when a
  reply is continued, the model is sent what it thought before, so it carries on instead of
  reasoning its way to the same step again. Earlier turns are sent without it, as before.
- **Chat titles are asked for with thinking off** on a model that can switch it off: a title in a
  second instead of a paragraph of reasoning about six words.

## 2.0.0-beta.4 — 2026-11-07

The harness spec is **3.1.0**, pinned to LLeMbas CLI v2.0.0-beta.2.

### Changed

- **A chat's system prompt is made once and sent unchanged** (harness spec 3.1.0, "the prefix
  stays still"). It was composed again for every reply, so anything in it changing -- the date at
  midnight, a memory, the plan, Plan mode, a personality -- made the model's server read the whole
  chat again: on a long chat, minutes on a local model and the full input price on a cloud one.
  It is now kept with the chat and made again only after a compaction, for another model, when the
  offered tools change, or when you edit the chat's own system prompt. What changes during a chat
  reaches the model as a short note after your next message instead -- the date (on the first
  message and when it changes), a memory you edited, Plan mode switched, a plan you chose, a
  personality or custom instructions changed. The note is kept with that message and sent the same
  way from then on; it is not shown in the transcript. An instance's, a folder's or a model's
  system prompt edited during a chat applies from its next compaction or a new chat.
- **The tool list stays the same for the whole chat.** `python` is offered from the start wherever
  Python in the browser is switched on, and says it is unavailable while no page of the chat is
  open; Plan mode no longer takes the tools that change things out of the list but refuses them
  when called, and `plan_submit` is offered in every mode and says so outside Plan mode; reading
  skills stays offered with none. The last round after a limit is reached, or after a plan is put
  aside, keeps the list too: it is told the tools are withdrawn, and a call in it is not run.
- **Compaction asks for its summary as the next turn of the same conversation** -- the same system
  prompt, tools and messages, then the summary request -- instead of a separate request with the
  conversation pasted into it, which was a full re-read and, capped to fit, lost the middle of a
  long chat. The summary request's tokens, cached ones included, are counted in usage like a
  reply's.
- **`schedule_list` starts with the time it is now**, since the system prompt no longer carries a
  clock.

### Fixed

- **Saving a file that is not there yet makes it**, instead of answering 403 "No such file or
  directory".

## 2.0.0-beta.3 — 2026-11-04

### Changed

- **One way to say what an action did: a toast**, at the bottom right. Saving, deleting, testing a
  connection, uploading -- every page now says it the same way, whether it saves in place or
  reloads; before, a page that reloaded put a box at its top, where nobody was looking. A box stays
  in the page only for what is a state of it: a wrong password on the sign-in form, a standing
  warning, a connection's last error. The file editor says "Saved." as a toast too, and its bar
  keeps only whether the file has unsaved changes.
- **Every "are you sure?" is the same dialog**, in the theme. Removing the instance logo and a
  model's image now ask first, like every other delete. Tests keep it so: a result box without
  `data-flash`, or a browser `confirm()` / `alert()` / `prompt()`, fails the build.

### Fixed

- **Python in the browser runs.** Pyodide 314 is ES modules only and refused the classic worker
  the `python` tool and Run used ("Classic web workers are not supported"), even for
  `print("hello")`. The worker is a module worker importing `pyodide.mjs`, which the lock now pins in
  place of `pyodide.js`. **Fetch Pyodide again** (Admin → General): the copy already on a server is
  shown as missing until it has the new file.
- **Change password** has the same gap between its fields and its button as elsewhere (beta.2 left
  them touching).

## 2.0.0-beta.2 — 2026-11-04

### Changed

- **Files is a file manager in the whole window.** A path bar with New file, New folder and Upload;
  the folder tree and the list side by side, each scrolling on its own; a whole row opens what it
  names, with its type, size and date in line. On a phone the tree folds away and the buttons keep
  their icons.
- **A file opens in the editor.** A text file you may change opens straight in CodeMirror, with its
  highlighting, beside the tree; Markdown and HTML have Edit and Preview. A file you may only read,
  an older version, an image or a binary opens in the viewer. Versions are a menu on the file's bar.
  The old `/files/edit` address leads to the file.
- **A chat with no start folder works in its person's home**, not at the organisation's root: a
  model that saved `notes.md` put it where everybody could see it.

### Added

- **New file**: name it, and it opens in the editor.
- **Run, for Python files**, when an administrator has switched Python on and fetched Pyodide: a
  ▶ on every `.py` row and on the file's bar runs it in this browser (Pyodide, in a worker), with
  what it printed under the file, and Stop.

### Fixed

- **A 2.x installation is never offered a 1.x release.** The stable channel, automatic updates and
  `deploy/update.sh` keep to the running major (from 1.7.3), so the Update button on a 2.0 beta can
  no longer step back onto 1.7.x.
- **The Copy button beside a new invite link copies it.** It named the link instead of the field
  holding it, so it did nothing; it now copies and turns green.
- **Test & refresh and Check balance on a connection update their row again.** Inside a form that
  saves in place they took over that form's whole-page swap, and the row's answer replaced the
  page with an unstyled copy of the row.
- **Files opens in a member's home.** Only an organisation's owner and admins can read `/`, so
  for everyone else the explorer opened on "Access denied". It now starts in `/home/<name>/`, and
  `GET /api/v2/files?path=/` answers with that listing (its `path` says where).
- **A new chat on a phone opens at the top of its welcome**, not scrolled past the artwork.
- **Change password on a phone** no longer has an empty row under the current password.
- **The file editor highlights code again.** `@lezer/lr` imports esm.sh's `/node/process.mjs`, which
  this server does not have, so every language that parses failed to load and the editor opened as
  plain text. The import map now names a stub of its own for it, and a test checks every import.

## 2.0.0-beta.1 — 2026-11-03

The first beta of LLeMbas 2.0, a new major: one file system for chats, organisations, prices instead
of credits, provider types, and a new web UI. It starts on a new database: the 1.x one is renamed
`lembas.db.old` and nothing is carried over by itself — export from 1.7.3 first, then import (see
*Import and backups* on the wiki). Works with LLeMbas CLI 2.0.0-beta.1, LLeMbas Desktop
1.0.0-beta.1 and LLeMbas for Android 1.0.0-beta.1, and with no 1.x client. Harness spec 3.0.0.

### Changed

- `GET /api/v1/instance` also returns `scope`, the presented token's scopes, so `lembas login --token-stdin` can check that a handed-over token can link a computer.

- **Settings save in place.** Saving a form under Settings, Administration or Scheduled no longer
  reloads the page: the page is redrawn where it stands — same scroll position, the same sections
  open — and what was saved, or what went wrong, is said in a toast. Without JavaScript every form
  posts as it always did. A create that opens the new thing's page, or a delete that leaves it,
  still goes there.
- **Drag and drop.** A chat is moved into a folder by dragging it onto the folder (or onto *Chats*
  to take it out), or from its new *Move to folder* button, which works from the keyboard and on a
  phone. The models list and the custom tools list are put in order by dragging their numbers, by
  touch on the same handle, or with the arrow keys; dragging on a filtered page or page 2 moves
  only the rows shown. The models list has no up and down arrows any more. A model's fallback list
  is put in order the same way, and saved with the model's page.
- **Files.** The organisation's file tree has pages of its own (the folder button in the sidebar):
  an explorer with the path above, a folder tree beside the list on a wide screen, upload (also by
  dropping files on the list), new folder, rename, move (drag a row onto a folder, the tree or the
  path, or *Move* in its menu), delete to the trash and restore, and every version of a file with
  *Restore*. It shows what you can see and nothing more. A file opens in a viewer — Markdown
  rendered, code highlighted, text as text, an HTML file only in a sealed frame that cannot reach
  this page, its cookie or the network, an image as an image, anything else as a download (always
  `attachment`, never run) — and a text file up to 1 MB in an editor (CodeMirror 6, vendored),
  which saves without leaving the page and refuses to overwrite a file that changed since it was
  opened unless you say so. Without JavaScript the editor is a text box that still saves.
- **`show` is a card in the conversation.** A file a model shows you is a card with its name and
  path; *Open* shows it in the viewer beside the conversation, and a card that arrives while you
  watch opens by itself on a wide screen. The card is checked again when opened, against what the
  chat may reach now. A linked device's file opens the copy it sent.
- **What a chat may reach, as a tree of ticks.** *Chat settings → Files → What it may reach* shows
  the tree with a level per ticked path (no access, read only, read and write, read, write and
  commit); below a ticked folder everything comes with it unless ticked otherwise, and a folder
  above a ticked path that is not ticked itself is drawn as a *passage* — not listed, not readable,
  the ticked path inside reached by its full path only. Saving gives the chat grants of its own;
  *Use the data group's preset* goes back. The same editor sets a data group's *Preset* and
  *Ceiling* (Administration → Data groups, or your own group under Settings → Data).
- **Undo a chat's file changes.** *Chat settings → Files → Undo its file changes* lists every file
  the chat wrote — put back as it was before the chat's first change, or, for a file the chat made,
  moved to the trash — marks one somebody changed since, and does it on confirmation, each as a new
  version.
- **Memory: export, import, forget.** Settings → Memory exports your memories (one data group or
  all) as the export file LLeMbas 1.7 writes, imports such a file — into the group of the same name
  or one you choose — and reports what it took and, by name, what it left and why, and forgets every
  memory of one group at once.
- **One search over chats and files.** The search page has a *Files* tab, from the search index and
  only what you may read; chats are also found by meaning, not only by their words. The
  Extraction page shows the index — what is waiting, done and failed, pieces and vectors, the
  indexer's state — with *Rebuild the index*. *Piece size* and *Overlap* are gone: the index cuts
  text by tokens itself.
- **Ctrl/⌘ + K is a palette**: go to a chat, a file, a model or a setting by typing; *Commands…*
  in it opens the slash commands as Ctrl/⌘ + K used to.
- **`@` offers files in the tree** that the chat can read; the path goes into the message and the
  model reads the file itself.
- **Invites.** Administration → Invites makes a single-use link into your organisation — for one
  address or anyone, as a member or an organisation administrator, for 1, 7 or 30 days — shown
  once, and lists the ones waiting so they can be revoked. The link opens a sign-up page that makes
  the account and spends the invite.
- **First run.** After the first account, a short wizard names the organisation and the instance
  and hands over to Connections.
- **A logo.** Administration → General takes a PNG, JPEG or WebP (up to 512 KB) shown where the
  instance's name is, in place of the leaf; the themes stay as they are.
- **Web Push is off by default.** A browser's push goes through its maker's relay, so it is now an
  administrator's choice (Administration → General), with that said beside the switch; notifications
  while a page is open, and the apps' UnifiedPush, work either way. A push says only that something
  is waiting — never a chat's title or a reply's words.
- **Python in the browser can be switched on** (Administration → General, off by default) once
  Pyodide is on the server: a chat page then runs the `python` tool in a worker in your browser.
  Pyodide does not ship with LLeMbas (it is about 13 MB): *Download Pyodide* on the same card, or
  `lembas-server fetch-pyodide`, fetches the pinned release (314.0.7, the core and the standard
  library, no packages) once from its own address, shows how far it has got, and keeps the files
  only if every one matches the size and SHA-256 committed with LLeMbas. They are kept in the data
  directory and served by this server; nothing is loaded from anywhere else afterwards. *Remove*
  deletes them and switches the tool off.
- **A chat works with files.** In an ordinary chat the model has the file tools of the harness
  spec (3.0.0), over the organisation's file tree: `read`, `write`, `edit`, `list`, `glob`,
  `grep`, `search` (by meaning and words, over the search index), `mkdir`, `mv` and `rm` (to the
  trash), with the same names, descriptions and answers as the LLeMbas CLI's — `edit` matches the
  way the CLI's does, forgiving whitespace and indentation.
  Every one goes through the chat's access, so it reaches only what the chat was granted, and a
  refusal says why in the spec's words. An existing file is changed only after the chat has read
  it, and not if it changed since. `show` opens a file for you beside the conversation, and
  `python` will run Python in your browser once the page can (not yet: it is never offered).
  An agent chat keeps its device's own tools.
- **Tool results are kept short without losing anything.** Every tool result the model gets
  starts with an id (`[#0001]`); a read says its lines and a short hash of the file; reading an
  unchanged file again, or repeating a listing or a search with the same answer, gives a one-line
  pointer to the earlier result instead of the content twice; a long output keeps its beginning
  and end; an edit answers with its diff. Every result is stored with the chat, whole, and the
  new `recall` tool shows any of them again. Nothing already sent to the model is ever changed, so
  the prompt cache keeps working. Compacting a chat adds a table of the files read in the turns
  it summarises (the newest read of each file, at most 50); a reply that was regenerated or
  deleted takes its reads with it.
- **A chat reads its instruction files.** `AGENTS.md` (or `CLAUDE.md`) files are collected from the
  top of what the chat may see down to its starting directory, outermost first, and sent with the
  system prompt — only ones the chat can read. The model is also told which paths it can reach and
  how, and where relative paths start.
- **Skills are files.** A skill is `skills/<name>/SKILL.md` in the file tree — in your
  `/home/<you>/skills/`, the organisation's `/skills/`, or a `skills/` directory on the way to the
  chat's starting directory, the nearest winning a name. `skills_list`, `skill_view` and
  `skill_manage` work on those files (a new skill goes to your own skills directory; revert puts
  back the file's previous version), and editing the file works too. A new skill's name is
  lowercase letters, digits and `-`, up to 64 characters; a `SKILL.md` made elsewhere is offered
  under any one-line name up to 64 characters, and found ignoring case, with `_` and spaces read
  as `-`.
- **The library, reports and the canvas are gone; their work is files now.** Knowledge bases and
  their documents, notes, the database skills, reports, sharing of library items and the canvas
  panel with its scratch document are removed — their pages, the *Library* entry in the sidebar,
  the `@` menu's library section, the composer's *Knowledge* option, the chat settings' knowledge
  boxes, the `/knowledge`, `/notes`, `/skills` and `/reports` commands, the tools
  (`knowledge_search`, `knowledge_get`, `notes_search`, `note_view`, `note_manage`, `report_*`,
  `scratch_write`), their permissions and model switches, and the old library index with its
  rebuild card. Notes, reports and documents are files in the file tree, searched with `search`.
  A schedule that files a report now writes it as a Markdown file in `/home/<you>/reports/`.
  Memories stay as they were (Settings → Memory; the forms post to `/api/memories`), and `/mcp`
  serves the `memory` tool alone. `/api/v2` chats no longer carry `knowledge_bases`, and the
  stream has no `canvas` frame. A helper sent from a chat now sees exactly the files its chat
  does.
- **Organisations.** Every account belongs to one organisation, with a role there (owner, admin or
  member) beside its role on the instance. An existing account, and one made without saying
  otherwise, is in the first organisation; whoever sets an empty instance up runs the instance and
  owns that organisation.
- **An organisation can be narrowed to some of the instance's models.** With no list, it sees every
  model the instance offers, as before; with one, its people see only those (and still only the
  ones their groups may use). (The screen for it comes later in the beta.)
- **No open sign-up.** The *Registration* switch and `LEMBAS_ALLOW_SIGNUP` are gone, and so is the
  *Create one* link on the sign-in page. Past the first run, an account is made by an
  administrator or from an invite: a single-use link into an organisation that expires (a week by
  default) and can be tied to one email address. (The invite screens come later in the beta.)
- **A blob store.** File contents live in a second database beside the first,
  `lembas-blobs.db`, by content hash and in parts of about 4 MB, so the same file stored twice is
  kept once and nothing reads a large file whole. A backup takes it with the main database (see
  *Backups*).
- **A file tree per organisation**, kept in the database: `/home/<you>/` for each person (private
  to them), `/skills/` readable by everyone in the organisation, and directories the
  organisation's admins make. Every write is a version recording the chat and message that made
  it; deleting moves to a trash that can be restored from; a rename moves everything below it.
- **Access to the tree is decided in one place**, at four levels — none, read-only, read/write
  (stage), read/write (commit). A person has what they own and what is shared with them, a person,
  a group or the whole organisation; an instance administrator gets nothing for being one. A chat
  can be narrowed further by its data group's preset and floor and its own grants, and a directory
  granted under one that is not is reached only by its full path. Refusals use the wording of the
  harness spec's file system contract, so the server and the CLI say the same thing.
- **Upgrading from 1.x sets the old database aside.** The first start of 2.0 renames a 1.x
  `lembas.db` to `lembas.db.old` (its `-wal` and `-shm` with it, after a checkpoint) and starts on a
  new, empty database; nothing is carried over by itself. `uploads/`, the secret key and `backups/`
  are not touched, so going back is installing 1.7.x and renaming the file back. If
  `lembas.db.old` already exists and the database is still 1.x, the server refuses to start and
  says why, rather than overwrite either.
- **Import from 1.x** (Administration → Import, or `lembas-server import old`). The library in
  `lembas.db.old` comes across as files in the chosen person's home, under
  `/home/<person>/Imported/` — private to them until they share or move them: a Markdown
  file per note and per report, `Skills/<name>/SKILL.md` per skill (its 1.x revisions become the
  file's earlier versions), and `Knowledge/<base>/` with each document's original upload when it
  is still in `uploads/`, its extracted text otherwise. The old file is only read (through a
  private copy); running it again skips what is already there; with several 1.x accounts each gets
  a folder of its own. Memories come across only when asked for, into the 2.0 account with the same
  email address. A report names everything taken and everything left, with the reason.
- **Import an administrator's export** (Administration → Import, or `lembas-server import admin
  FILE`): the file 1.7.3 writes brings connections (an `anthropic` kind becomes the Anthropic type,
  a known cloud host its own type, anything else OpenAI-compatible; the provider name is kept),
  models (prices in money, settings, and capabilities as an override only where they were set by
  hand), data groups, speech, web search and image settings, image workflows, custom tools and MCP
  servers. The passphrase is checked before anything is written; keys the file left out are
  listed to be typed in again; what 2.0 has no place for is named and dropped. Memory import
  (Settings → Memory) and this share one reader.
- **Backups.** A backup is now one archive, `lembas-<time>.tar.zst` (`.tar.gz` without the new
  `backup` extra): both databases taken with SQLite's online backup and checked, `uploads/`, and a
  manifest with every file's size and SHA-256 — and the secret key, encrypted under a passphrase,
  when one is given. Administration → Backups lists them, backs up now, downloads, deletes, runs
  them daily at a set time (keeping the newest of each of the last N days and N weeks), and
  restores: an archive picked or uploaded is checked (manifest, checksums, `integrity_check`, same
  major version) and staged, and put in place at the next start, the data it replaces moved to
  `pre-restore-<time>/`; stored keys are re-encrypted when the backup carried its own secret key.
  `lembas-server backup` writes the archive, `lembas-server restore FILE` stages one, and
  `LEMBAS_BACKUP_DIR` puts backups on another mount.
- **The container image** installs the `backup` extra, and `.dockerignore` keeps a 1.x
  `lembas.db.old`, backups and a staged restore out of an image built from a working directory.
- **Credits, plans and the monthly token budget are gone.** So are the *Credits* admin page, the
  balance in the chat header and in Settings, the *Grant credits* permission, the `admin:credits`
  token scope, the *Tokens a month* group limit, and every refusal that came from them — in a chat,
  through `/v1` (no more 429 for a used-up month) and for speech and pictures. Nothing is refused
  for what it costs.
- **What a reply cost is kept on the reply.** A model's prices (Admin → Models) are plain money in
  the instance's currency (USD unless set; one setting for now); when a reply is written, its cost
  and the price applied are stored with it, so changing a price never rewrites old replies. A
  chat's usage panel shows the total. Usage is counted per person, month and model — tokens in,
  cached and out, requests, pictures, speech and cost — for the usage figures; `/v1/usage` reports
  the month's tokens and `cost_money`, with the old credit fields null.
- **A search index over the file tree and your chats.** Files are indexed when they are written —
  text, Markdown, code, JSON, and the text of PDFs and Word (`.docx`) documents, up to 25 MB — and
  chat messages when they are complete. Content is indexed once per content hash, so a copy, a
  rename or a move costs nothing. A `.lembasignore` in a directory leaves paths out the way a
  `.gitignore` does (`*` alone switches a directory off). Text is cut into pieces of at most 480
  tokens by the harness spec's rules, so an embedder that refuses long input no longer loses a
  document; a piece it still refuses is cut in two, never dropped.
- **Search fuses keywords and meaning, then asks access.** Keyword matches and, with an embedding
  model, the nearest pieces by meaning are fused by rank; only then is each hit checked against
  what the person, or the chat, may read, so a file outside a chat's grants is never found from it,
  not even as a count. A chat is found by its owner. The meaning half needs `sqlite-vec` (pinned
  to 0.1.9 in the `search` extra, which a standard install has); without it, or without an
  embedding model, search is keywords only and no vectors are written.
- **Link protocol 3, and only 3.** A LLeMbas CLI links to a 2.0 server only as 2.0: discovery
  (`/.well-known/lembas.json`) says `protocol: 3` and `protocols: [3]`, so a 1.x CLI refuses to log
  in and says which side to update, and a link whose hello says 1 or 2 is closed with 4400 and
  *update LLeMbas CLI to 2.0*. An agent chat runs on the chat's model and no other: the *answered
  on its own model* note is gone, and a device that cannot use the chat's model refuses to start
  the session, which the reply shows as its error.
- **`/mcp` is the memory and nothing else.** It offers the `memory` tool and a resource,
  `lembas://memory` — the entries as the memory block of a system prompt shows them, which a
  LLeMbas CLI reads as a session starts. Both answer within the chat's data group when a call
  names the session it is made for, and refuse a session that is not the device's. A token needs
  the new `memory` scope; `library`, its old name, still counts as `memory` but is no longer
  offered for a new token.
- **The app sees the `show` card: `/api/v2` is version 2.** A tool call in `/api/v2` may carry
  `show` — the file's path, name, kind, language, line, ids, hash, size and type, never its text
  (a device's card adds `source` and `shown_id`) — and `GET /api/v2/chats/{chat}/show?node=…`
  (`&version=…`) or `?shown=…` returns the file as plain text, at most 1 MB, checked again against
  what the chat may reach now; an HTML file comes back as its source. Because chats lost
  `knowledge_bases` and the stream its `canvas` frame, the app API's version (`app_api` in
  discovery, `api` in `/api/v2/me`) is now 2; an app written for 1 should be updated with this
  server.
- **A linked device can show you a file.** The CLI's `show` tool, in an agent chat, sends the
  file (up to 1 MB); it is kept with the chat and drawn as the same card a chat's own `show`
  makes, and read back as plain text only. Deleting the chat deletes it.
- **Prototypes are gone; `show` replaces them.** A model no longer answers with a live HTML page
  in a fenced `prototype-*` block: the renderer draws such a block as ordinary code, and the
  prototype panel and its route, the *Prototypes* settings under General, the *See prototypes*
  permission, the chat's prototype switch and the prompt's prototype guidance are removed. A
  device is sent no `prototypes` with its session any more. A file to look at is opened with
  `show`; an HTML file a linked device shows is drawn in a sealed frame that reaches neither the
  instance nor the network.
- **A connection has a provider type.** OpenAI-compatible (a server of your own: llama.cpp,
  llama-swap, vLLM, Ollama, LM Studio), OpenAI, Anthropic, DeepSeek or OpenRouter, replacing the
  *OpenAI dialect / Anthropic* choice (an Anthropic connection stays Anthropic, a connection to
  a known cloud address becomes its type). The type decides what used to be guessed or set by
  hand: the default address, where a reasoning effort is sent (OpenAI's `reasoning_effort`,
  OpenRouter's `reasoning`, nothing for DeepSeek, both forms for a server of your own), how cached
  tokens are read (DeepSeek's cache hits now count), and whether the provider reports what a reply
  cost. This holds for `/v1` too.
- **Detect.** Paste an address on the Connections page and press *Detect*: a known cloud address
  is recognised without a request; anything else is asked, at that address only, what it is —
  llama-swap, llama.cpp, Ollama, LM Studio or vLLM — and the form is filled in (llama-swap: one
  model at a time, unloaded with `/unload`).
- **Capabilities are detected, and what you set wins.** On every refresh a model's context
  length, vision, tools, reasoning and embeddings are read where the provider says (llama.cpp's
  `/props`, Ollama's `/api/show`, LM Studio, OpenRouter's model list, vLLM's and Anthropic's
  lists). The model page shows what was detected beside a choice of *As detected*, *Yes* or *No*
  for each, and a context length typed there; a choice made by hand is never overwritten.
- **Connection health.** Every enabled connection is checked every few minutes, and on *Test &
  refresh*: a dot on the Connections page says answering, loading a model (llama-swap starting
  one), unreachable, or answering with an error, with the time it took.
- **The provider's balance.** *Check balance* reads what DeepSeek or OpenRouter says is left, or,
  with an optional billing (admin) key, what OpenAI or Anthropic says was spent in the last 30
  days. It is shown as the provider's own figure, never mixed into the instance's estimate, and
  nothing a reply does waits for it or fails on it. The billing key is encrypted and shown masked.
- **A currency per connection.** A model's prices are in its connection's currency (USD unless
  set), and a reply's cost is in it; the General setting is now the default for a new connection
  and the currency of speech and picture prices. Where the provider reports a reply's cost itself
  (OpenRouter), that figure is kept instead, marked as the provider's. Costs in different
  currencies are never added together: `/v1/usage` gives the month's cost per currency
  (`month.cost_by_currency`), and `month.cost_money` only when one currency is involved;
  `/api/v1/admin/usage` names each row's currency (none, and no amount, for a row in which two
  currencies met) and lists the exact amounts per account, month and currency in `costs`; and an
  account's page under Administration → Users shows the month's cost, one amount per currency.
- **Fallback models, opt-in.** A model can list fallback models, in order. When its connection
  cannot be reached, times out or answers with a server error before anything was written, the
  next one answers instead — never after Stop, never for a refused request, and only models in the
  chat's data group. The reply opens with a line saying which model answered, and the message
  records that model and its cost. The line is kept with the reply's details, not in its text, so
  it is never sent back to the model in later turns. With none listed nothing changes.
- **One approval signs in an app and its agent.** A device login may ask for a second set of scopes,
  `agent_scope`, beside `scope`: the approval page shows both, and the one approval hands over two
  tokens — the app's and the agent's (the LLeMbas CLI the desktop app runs beside itself). A login
  that asks for one token gets one, as before; discovery says a server can do this
  (`login.device.agent_scope`).
- **An app is not a device.** A token with the `app` scope and not `link` (the Android app, the
  desktop app's window) is listed under *Apps* in Settings → Devices, and never among the devices
  an agent chat can be started on — on the page or in `/api/v2/devices`.
- **The apps can browse your files.** `GET /api/v2/files?path=` lists a directory and
  `GET /api/v2/files/content?path=` returns a file's text (up to 1 MB; an HTML file as its source;
  anything that is not text, or larger, with `withheld` and why), both through your own access to
  the tree, as the file pages are.

## 1.7.3 — 2026-10-27

The first long-term-support patch: export what you want to keep before 2.0, and updates that stay on 1.x.

### Added — for the move to 2.0

LLeMbas 2.0 starts on a new database and does not carry a 1.x one over. 1.7 is a long-term-support
line, and its patches may carry the tools for exporting what you want to keep; nothing else new.

- **One export format.** Every export is a JSON file that says what it is (`lembas-export`, format
  version 1), which LLeMbas version wrote it and when, and lists its items each with a type and a
  name -- so an importer can report exactly what it took and what it could not. Keys and other
  secrets are never in the file in clear: with a passphrase they are encrypted (scrypt and Fernet,
  a new salt per file); without one they are left out, and the file lists each one left out.
- **Export the configuration** (Admin → Updates → *Export the configuration*): connections and
  their models (with prices, kinds and every per-model setting), data groups, speech-to-text,
  text-to-speech, web search, image generation and the other service settings, image workflows,
  custom tools and MCP servers, as one file. Give a passphrase to take the keys along. The same from
  a shell: `lembas-server export admin --out FILE [--passphrase-env VARIABLE]`, which writes the
  file readable by its owner only and names every key it left out.
- **Export your memories** (Settings → Memory → *Export*): your memories as a file, each with its
  data group, all of them or one data group's. Only ever your own. For somebody who cannot reach the
  page, an administrator can run `lembas-server export memory --user EMAIL [--group GROUP] --out
  FILE`.

### Fixed

- **Updates stay on the major version that is running.** The stable channel, the Update button,
  automatic updates (including *Every release*) and `deploy/update.sh` now offer and install only
  releases of the running major version: a 1.x installation is never moved to 2.0 by itself, because
  2.0 does not carry a 1.x database over. When a newer major is out, the Updates page says so in one
  line; moving to it is done by hand.
- **An update helper installed by an older release is caught.** The helper runs its own copy of
  `deploy/update.sh`, installed by `install.sh`, and an older copy would still take the newest
  release whatever its major. The Updates page now says when the copy is an older one, and nothing
  is requested through it while a newer major exists. Re-run the installer with
  `INSTALL_UPDATE_HELPER=1` to replace it.
- **An agent chat no longer says the device "answered on its own model" when it did not.** The
  notice compared the model this server sent with the one the device reported, letter for letter
  and only in one form; a LLeMbas CLI that names the model another way -- without its connection
  prefix, without the provider, or in another case -- got the notice on every new session although
  it was running the chat's model. The two are now compared by the model's own name, and the notice
  appears only when the device really runs something else.

## 1.7.2 — 2026-10-25

A device that logs in again stays one device.

### Fixed

- **Logging a device in again left an offline twin holding its agent chats.** A device signing
  its old token out may now name the new one (`DELETE /api/v1/token` with
  `{"replaced_by": "<new token>"}`): when that is a live token of the same account, the old
  device's agent chats, and any deletes still waiting for it, move to the new one before the old is
  revoked, and the audit log says how many. LLeMbas CLI 1.5.2 does this on every login again.

## 1.7.1 — 2026-10-23

The chat window, fixed where it was felt: thinking that closes when it ends,
text that is not held back, a Stop that stops, a page that keeps up with a long
reply, and a message box that shows what is typed.

### Added

- **Markdown is highlighted as you type**: headings, emphasis, code, links,
  lists and quotes are coloured in the message box, every character kept
  where it is.

### Fixed

- **A thinking block closes when the model moves on.** It stayed animated --
  "Thinking…" -- until the round ended, and in the last round until the whole
  reply had; only then did it say "Thought for …". It now becomes a step of its
  own the moment the model starts writing prose or a tool call, and says how
  long it thought there and then. The same on a linked device's chats.
- **The last words before a tool call are no longer held back.** The text was
  complete, but its last few characters waited in a buffer -- against a
  `<think>` tag that was never coming -- until the tool call appeared. Only a
  tail that could really start a tag is held now (the LLeMbas CLI's rule).
- **"Preparing …" while a tool call is written.** A long `file_write` streams
  its whole file before anything runs, which looked like a hang; the status
  line now says which tool is being prepared, as the CLI does.
- **Stop stops at once.** It was read only between streamed chunks, so it did
  nothing while there were none: a long prompt still being processed upstream,
  a tool running (a picture: minutes), a compaction -- and after a tool round it
  even started the next request first. Stop now cancels whatever the reply is
  waiting on and closes the upstream connection, and the chat's title is not
  asked of the model after a Stop. A linked device is waited on for two seconds,
  not ten.
- **Editing or regenerating while a reply is written stops it and goes ahead**,
  instead of refusing with "wait for it to finish, or stop it".
- **A long reply no longer lags the page.** The text still being written was
  rendered whole -- code highlighted, languages guessed -- many times a second,
  on the one event loop that also answers Stop. Finished paragraphs are now
  rendered once, code is highlighted when the reply ends, and a busy follower
  backs off.
- **A sent message can no longer appear twice.** The transcript's five-second
  check for new messages could cross a send and add the same message and its
  streaming reply a second time -- both copies animating. Every swap into the
  thread now drops a message already on the page, the check stands down while a
  message is being sent, and a double submit is dropped.
- **Stop shows it is stopping.** The button stayed live and nothing changed
  until the reply ended; now it says "Stopping…" at once, and says so if the
  stop could not be sent.
- **The page does less on every streamed frame.** Handlers meant for whole
  page changes -- the composer's repaint, code-copy buttons, the steps' open
  state, read-aloud -- ran many times a second during a reply. Typing while a
  reply streams no longer lags.
- **The message box shows what is typed.** The interface font draws
  programming ligatures, so `...`, `###`, `->`, `==` and others turned into
  single merged glyphs as they were typed -- the first dot seemed to vanish.
  Ligatures are off everywhere: what you read is what is there.
- **The microphone says what went wrong**: permission refused, no microphone,
  or the microphone in use by another program, instead of one sentence for all.

- **An image counts by its dimensions** in every estimate the server makes. It
  counted nothing in the context estimate, and on an Anthropic connection its
  base64 counted as text -- a large picture left no room for the answer, which
  was cut off at a thousand tokens.

## 1.7.0 — 2026-10-21

A third door for a native app: the chats as JSON (`/api/v2`), behind a bearer
token with the new `app` scope -- what LLeMbas for Android signs in to. And four
fixes from a review: downloads of non-Latin-1 filenames, client addresses behind
Docker, `/v1` streams left early, and upload chat tags.

### Added

- **`/api/v2`, the app's API.** The chat list, a chat with its settings and its
  messages (paged by id), sending, stop, edit, regenerate, continue, carrying
  out a plan, answering a card, changing and deleting a chat, attachments,
  models, folders, linked devices and the account -- JSON in and out. Every
  route calls the core its page twin calls, so sending, queueing, the reply
  limit, model access, data groups and the card rules hold through either door
  alike. A token never reaches what its holder could not do in a browser.
- **The reply as JSON server-sent events**
  (`/api/v2/chats/{id}/messages/{id}/stream`): the same `Generation` the page
  follows, under the same rules -- every frame carries the whole block, a
  frame is sent only when it changed, a round closes in one frame -- so an app
  that reattaches late gets the whole state at once. Steps carry the model's
  markdown as written, never HTML.
- **The `app` scope**, grantable through device login like `models`, and
  `app_api` in `/.well-known/lembas.json`.
- **Push for the app.** `/api/v2/push` registers a UnifiedPush endpoint --
  the same Web Push the browsers get, sent by the same code -- under the
  app's token; signing the token out removes it (a new nullable
  `push_subscriptions.token_id` column).
- **A card waiting with nobody watching is announced**, as a finished reply
  already is. The notification carries the chat and the card, so the app can
  answer an approval from it.
- **The contract as files**: `tests/fixtures/api_v2/` holds one example of
  every shape and every stream frame, written by the serialisers themselves;
  the app pins them and parses each in its own tests.

### Changed

- The page's chat routes now call shared cores (`write_turn`,
  `start_new_chat`, `rewind_to`, `regenerate_reply`, `plan_prompt`,
  `answer_card`, `apply_chat_update`, `delete_chat_now`). No behaviour changed.
- **`LEMBAS_FORWARDED_ALLOW_IPS`** names the reverse proxy whose
  `X-Forwarded-For` is believed (addresses or networks; default `127.0.0.1`).
  `docker-compose.yml` sets it to the Docker bridge, so a proxy on the host is
  believed there too.

### Fixed

- **A file whose name is not Latin-1 can be downloaded.** `Žiadosť.pdf` was
  stored and then answered every download with a 500 -- in the web UI, the
  library, `/v1/files` and the app. The header now carries an ASCII name and
  the real one (`filename*`, RFC 6266), and a `"` in a name no longer breaks it.
- **Behind Docker, clients no longer share one address.** The proxy's
  connection came from the bridge's gateway and its forwarded headers were
  ignored, so every client looked alike: twenty failed sign-ins from anyone
  throttled sign-in for everybody, and a few device logins anywhere blocked
  every CLI, Desktop and app login for ten minutes.
- **A `/v1` stream the client left before its first byte is released.** Its
  in-flight count stayed up -- toward the account's reply limit -- until a
  restart, and the upstream connection stayed open.
- **An upload is tagged only with the uploader's own chat.** A chat id from
  the request naming somebody else's chat is dropped, and the agent prompt's
  list of a chat's files names only its owner's.

## 1.6.0 — 2026-10-20

Background helpers and a device's jobs, shown and controllable: one registry of
background work with the LLeMbas CLI (harness spec 2.0.0, from LLeMbas CLI 1.5.0).

### Added

- **A helper can run in the background.** `task` with `background: true`
  returns at once with a job id (`job1`, `job2`, ... per chat) and the reply
  carries on; when the helper ends, the chat is told with the spec's note --
  taken in at the reply's next step while it is answering, as a turn of its
  own when it is idle. `job_list`, `job_output`, `job_stop` and `job_send` work
  on that id across requests and restarts (a new `chat_jobs` table; nothing
  else in the schema changed), and `job_send` to a finished helper starts it
  again with its context intact. A helper has `report`, the one way to message
  the main agent before its final reply. The two kinds of helper are the spec's
  built-in agents: `explore` (reads and searches, the default) and `general`
  (the full toolset the chat allows; what `write: true` meant).
- **A Jobs strip above the composer** lists the chat's running jobs -- the
  helpers started here, and on an agent chat the commands and subagents the
  linked LLeMbas CLI runs in the background -- with how long each has run and
  a Stop button. A subagent row opens a side panel with the helper's
  transcript, followed live, and a box to message it. On an agent chat the
  strip reads the device's jobs (`_lembas/jobs`), stops over `_lembas/job/stop`
  and messages over `_lembas/job/send`; it polls itself while it has rows and
  is refilled from the device's status when a reply is taken up again.
- **A device's subagent and job events are shown.** A `task` block nests its
  subagent's tool lines; a job's note taken into a turn is shown where it went
  in; a harness-started turn (a job's note, a subagent's message) is mirrored
  into the chat as the harness's turn, not as typed in the terminal; an
  approval asked by a background subagent says which (`explore (job7) asks`).
  A device's `retract` now drops the step's partial text, as the CLI's own view
  does, and a plain notice reaches the status line.
- **`purpose`** -- the spec's one-sentence account of what a call is for -- is
  offered on every tool whose spec takes it (`task`, `memory`, `skill_manage`,
  `web_fetch`) and shown beside the call in the transcript; the tool itself
  never sees it.
- The prompt lists the models a helper may run on (`task`'s `model`), as its
  description promised; `{{agents}}` names the two kinds.

### Changed

- **The helper's preamble is the spec's** (`blocks/subagent.md`, the
  `core.subagent` fragment), with the agent's instructions
  (`prompts/agents/explore.md`, `general.md`) filled in -- the same words the
  LLeMbas CLI gives its subagents. The planning and asking bullets of the
  shared system text are the spec's `plan_tools` and `ask_tool` variables now,
  and a helper's prompt drops both: it has no plan tools and nobody to ask.
- `task`, `job_send` and `report` are the spec's `interact` risk class: a
  message to somebody, asked about in no mode and not withheld in Plan mode.
- The "Background job" badge says what wrote the turn: "Scheduled run" in a
  schedule's chat, "From the main agent" in a helper's, "Background job" for a
  job's or a helper's note.
- The admin Helpers card describes helpers as they are now.

### Fixed

- **Stop never reached a helper.** The reply's Stop was read only between
  streamed chunks, and a reply waiting on `task` streams nothing; the wait
  watches it now and stops the helper it was waiting on. A background helper
  is not stopped by its parent's Stop, as the CLI's are not.
- A helper's chat cut off by a shutdown was taken up again at the next start
  with nobody waiting for its answer. It is skipped.
- The helper setting `max_completion_tokens` was never enforced; it is the
  helper's own ceiling now, checked between rounds like every other.
- A helper stopped at its time limit showed as a success; its block says
  `stopped` and gives its account (which job, which agent, how many calls, how
  long, and that it was stopped at the time limit).
- The capacity rule ignored `Connection.one_model_at_a_time` and compared a
  helper only with the parent's model; it compares with every running helper's
  as well, as the spec says.
- The `{{agents}}` variable said "general (default)"; the hint on the helper's
  fragment named `subagent_run`.
- "Run now" on a report schedule held the browser's request open until the
  report was filed -- up to an hour. It fires and returns.
- Dead code and stale words: the unreachable crowd branch in the queue frames,
  the `allowed` set `_authorise` returned empty and nobody read, the `messages`
  schedule target the runner's docstring still listed, docstrings naming a
  `jobs.wake` that is gone, the orphaned "jobs chip" comment in the composer,
  and `Chat.rewound_at`, which was written and never read (the column stays;
  the schema is additive).

## 1.5.1 — 2026-10-20

A false warning on the update page.

### Fixed

- **"This is tagged 1.5.0 but reports version 1.3.0" during an update.** The
  note that flags a tag cut before its version bump compared the tag the
  checkout is at with the version of the running process. While an update is
  being installed the checkout is already at the new release and the old
  process is still answering, so a page drawn in that moment blamed a release
  that was cut correctly. It now compares the tag with the version the code at
  that tag declares, and names that version.

## 1.5.0 — 2026-10-20

Memory, notes and skills are the LLeMbas CLI's tools: one harness for both.

### Changed

- **The library's tools are the harness spec's.** A model is sent `memory`,
  `notes_search`, `note_view`, `note_manage`, `skills_list`, `skill_view` and
  `skill_manage` -- the same tools, words and shapes the LLeMbas CLI sends,
  with this server's facts filled in where the two differ (one memory about
  the person; notes without a scope; skills without supporting files or
  categories). A CLI linked to this instance now sees these names too.
- **Memory changes in one call.** `memory` takes one change or a list --
  add, replace, remove -- applied together or not at all, with the size limit
  (4,000 characters) checked on the result, so a full memory is made room in
  and added to in the same call. An entry over 400 characters is refused with
  the reason rather than cut short. A refused change shows the model what is
  remembered, so it can consolidate. A replaced memory keeps its place.
- **Skills change in one call** with `skill_manage`: create (from a
  description and instructions, or a whole SKILL.md), patch part of one,
  delete, or revert to the version before the last change -- a second revert
  undoes the first. Every operation is checked before any is written, so if
  one fails none is kept. `skills_list` lists them.
- Calls under the former names -- `memory_add`, `memory_forget`, `notes_get`,
  `notes_create`, `notes_edit`, `notes_delete`, `skill_get`, `skill_create`,
  `skill_edit` -- still run, as the call they mean, in a chat and over `/mcp`.
  Old transcripts keep their labels. The prompt texts name the new tools; an
  administrator's own wording, where there is one, is kept as it is.
- An approval card for a memory, note or skill change says what changes.
- Harness spec 1.2.0 (LLeMbas CLI 1.4.0): note and document ids are strings
  on both sides, and the conformance areas `fill`, `narrow` and `memory` run
  here as they do in the CLI.

## 1.4.0 — 2026-10-20

The web tools are the LLeMbas CLI's: the same names, words and behaviour.

### Changed

- **`fetch` is `web_fetch` now**, the harness spec's tool, word for word as
  the LLeMbas CLI sends it. A page comes back as markdown -- headings, lists,
  links with their full addresses, code blocks -- instead of flattened text,
  so a model can follow a link it read, and the page's own `<main>` or
  `<article>` is taken when it has one, with navigation, footers and scripts
  left out. A long page is read in parts: 20,000 characters at a time, with
  the offset to continue from at the end of each part, where before
  everything past the first part was cut off. A model or a transcript still
  calling it `fetch` gets `web_fetch`.
- **`web_search` is described the spec's way** too, and points a model at
  `web_fetch` for the pages that matter.
- **`/api/v1/fetch` returns markdown**, so a CLI reading pages through this
  instance gets the same page it would get by fetching it itself.
- Nothing to change in settings: the switch, the permission (`tools.fetch`)
  and the per-model tool settings are the ones they were. Harness spec 1.1.0.

## 1.3.1 — 2026-10-20

Reading a page after a search works again.

### Fixed

- **Fetch, notes, memories and skills answered "Unknown tool".** Since 1.3.0
  every call a model made to `fetch` was renamed to the harness spec's
  `web_fetch`, a tool this server does not have, so a model that searched and
  then tried to read a result failed every time, whichever model it was. The
  same happened to `notes_get`, `notes_create`, `notes_edit`, `notes_delete`,
  `memory_add`, `memory_forget`, `skill_create`, `skill_edit` and `skill_get`.
  A former tool name is now converted only when the name was not offered and
  the tool it stands for was; `todo` and `subagent_run` still convert as
  before. Harness spec 1.1.0, unchanged.

## 1.3.0 — 2026-10-18

Every chat can keep a plan, and any chat can be put into Plan mode.

### Added

- **A plan in every chat.** A model working on anything with a few steps now
  writes a plan -- what it found, what the work is for, and the work as phases
  of tasks -- and keeps it current as it goes: a task is marked as started,
  done or dropped, and work the plan did not foresee is added. The plan sits
  above the message box while anything on it is still to do (the task in
  progress, what is left, the last two done), with the whole card one click
  away, and the reply that last changed it shows the card as it stood then.
  It is the same plan the LLeMbas CLI keeps, from harness spec 1.1.0
  (`plan_write`, `plan_update`), and it is put in front of the model on every
  turn while it exists.
- **Plan mode for an ordinary chat.** The mode control beside the message box
  offers Normal or Plan. In Plan mode the model reads and searches freely but
  changes nothing -- every tool that writes to the library or runs something
  is withheld -- and finishes by putting its plan to you on a card: approve it
  and the model carries on and carries it out in the same reply with the tools
  it was planning for, send it back with what to change, or put it aside.
  Approval ends Plan mode. Agent chats keep their four modes.
- **Carry out this plan** on the plan card of any chat, not only an agent
  chat; an agent chat still switches to Edit, a chat just leaves Plan mode.
  The panel's own card carries the plan out as it stands now.
- A reply that says nothing -- only thinking, or cut off at the output limit
  -- is asked to continue, at most twice in a row, rather than ending with
  nothing said. The transcript shows that it was asked.
- Time, tool-output and output-token budgets for one reply, from the harness
  spec's defaults (15 minutes of work, 1 MiB of tool output, 200,000 tokens
  written); past one, the tools are withdrawn and the model is told which
  limit it reached and asked to answer from what it has. Time waiting for
  you does not count. They are instance settings (`loop_wall_seconds`,
  `loop_output_bytes`, `loop_completion_tokens` under General; 0 turns one
  off), without a field on the settings page yet.
- **An agent chat knows what the instance knows.** A chat on a linked device
  now gets the instructions it would get here -- the chat's own, its folder's,
  its model's or the instance's -- your personalization, which knowledge
  bases it may search, and whether it may write a prototype, sent with the
  session and again on every message, so a change made here reaches the
  device's next turn (harness spec 1.1.0, `_meta.lembas` on `session/new`
  and `session/prompt`; a LLeMbas CLI 1.3.0, each piece on its capability).
- **The plan card for a device chat is the structured one.** A device sends
  its plan as the same structure a chat here keeps, so the panel above the
  message box, the card in the reply and the plan it asks you to approve
  are drawn as for any other chat -- and a chat taken up again after a
  restart draws the plan the device has, without waiting for the next
  change. A device without it still sends its todo list, shown as before.
- **Edit and Regenerate on agent chats**, with a LLeMbas CLI 1.3.0: the
  device drops the turn and every later one from the conversation its model
  reads, and the edited or repeated message goes as a new turn. The files
  the device changed are not undone, and the controls say so. With an older
  CLI, or while the device is not linked, the controls stay hidden as before.
- **The library scoped to the chat for a device.** A library call the CLI
  makes for an agent chat names the chat's session (`_meta.lembas.scope` on
  `/mcp`), and is answered within that chat's scope -- its knowledge bases
  and its data group, exactly as the chat loop's own tools are; a session
  that is not that device's is refused. Without a scope, the account's
  default group, as before.

### Changed

- **The prompt is the shared one.** The core of what every model is told --
  tone, conventions, how to do a task, how to use tools, the plan -- is now
  the harness spec's own system text, word for word the one the LLeMbas CLI
  sends, as one fragment on the prompts page (*How to work*) in place of four.
  The prototype and library guidance and the four mode texts are the spec's
  too. An override saved for one of the replaced fragments is shown beside
  its successor as an older override to review; it is no longer sent.
- `knowledge_search` takes a `base`: the name or id of one knowledge base to
  search among those the chat may, with the available ones named back when
  there is no such base. `knowledge_get` takes an `offset` to read past what
  the first call returned. Both carry the spec's descriptions.
- `ask_user` is the spec's: a `why`, up to four questions each with a short
  header, options with the one the model recommends marked, and the answers
  handed back one line per question. The card shows the header and the
  recommendation.
- The helper tool is called `task`, with the spec's arguments (`description`,
  `prompt`, and `model` to run it on another model you may use); the old
  name `subagent_run` still works, as does `todo`, which becomes a plan with
  one phase. `agent` and `worktree` are accepted and ignored, with a note in
  the result.
- The plan is kept on the chat, with a snapshot on each message that changed
  it; a chat from before this release shows the plan it had.
- Carries harness spec 1.1.0 (planning, the shared system text, four new
  conformance areas), run here against `plan`, `prototype` and
  `library_scope`.
- The browser's own colour before any stylesheet has loaded is read from
  `tokens.css` rather than repeated by hand in the page.
- The sidebar's header makes room for a phone's status bar the way the chat's
  header does, and the composer's minimum height no longer applies on a phone,
  where there is no sidebar footer for it to line up with.
- Every size a stylesheet named as a bare number -- menu, dialog and chip
  widths, list and block heights -- is a token now, and every inline `style`
  attribute in a template is a class. The service worker precaches the two
  scripts it had missed, so the installed app works offline the first time.
- Dead stylesheet rules for the background-jobs panel, the talk-rules matrix
  and form, the old model picker, the admin page header, the connection card's
  header and footer, the directory row and the history sentinel are gone.
- Every event stream LLeMbas reads -- a model's reply, an Anthropic reply, a
  reply relayed through the `/v1` API, an MCP server's answer -- is read by one
  parser, which knows what servers really send: a last line with no newline
  after it, Windows line endings, a frame split over several `data:` lines,
  keep-alive comments, and frames with no blank line between them.
- A model's server failing before it had sent any of the reply -- llama-swap
  saying the model was unloaded because another client loaded a different
  one, or any other server error -- is asked once more before the failure is
  shown, since a second request usually succeeds.

### Fixed

- A reply being written no longer makes the page jump up and down. The
  transcript was scrolled by several listeners at once into a scroller that
  animated every scroll, every frame re-sent every block of the reply whether
  or not it had changed, and a round of tool calls closed in two frames with
  the text on screen twice in between. The stream now sends a block only when
  it changed, closes a round in one frame, and the page scrolls once per
  animation frame from one place. The waiting row and the metrics under a
  live reply keep one height; the metrics stay on one line and are cut with an
  ellipsis rather than wrapping; the "writing" dots do not come back after
  every tool call; a prototype shown inline keeps its height across rounds;
  and an image a model writes with `width` and `height` reserves its space
  before it loads.
- Opening a thinking or tool block while a reply streams no longer stops the
  page following the reply after the next tool call, and the open thinking
  box stays open as the block it becomes.
- A streaming error a server sends as a bare line inside a 200 reply --
  llama.cpp's way, often as the very last line -- is shown as the error it is,
  not as an empty reply; through the `/v1` API it is passed on as a proper
  error frame. An error a server frames as data is read the same way.
- A tool call whose fragments arrive without an index is assembled onto the
  right call: the one started last, not the first. A reply through an
  Anthropic connection to the non-streaming `/v1` API reassembles its tool
  calls by the same rule.

### Removed

- The prompt fragments that only an agent chat used -- the machine, the
  project listing, the project's own instructions, background commands, the
  rewind note, the helper-on-a-machine guidance -- which the linked LLeMbas
  CLI has assembled itself since agent chats moved there. They were on the
  prompts page and reached no model.
- The todo list above the composer, replaced by the plan.
- The old `POST /api/preferences/pinned-open` route, which nothing has posted
  to since 1.2.0 moved every sidebar section's state into one map. A choice
  stored under the old key is still read until the next change retires it.

## 1.2.0 — 2026-10-14

LLeMbas Desktop shows your computer as Local, and a device that allows no folders says so.

### Added

- In LLeMbas Desktop, the computer you are sitting at is shown as **Local**
  and listed first: in the new agent chat's device list, in the Agents
  sidebar's device sections and their session filter, and in an agent chat's
  header. Hover it to see the computer's name. Desktop says which computer it
  runs on, and a device of yours that signed in from that computer gets the
  label. In a browser nothing changes: every device keeps its own name. The
  label is for display only and changes nothing about what a device may do.
- When a device allows no folders at all, the directory browser in a new agent
  chat now says so, and how to add one: in LLeMbas Desktop, or with
  `lembas remote add <dir>` on that computer. Before, it said only that the
  device offered no directories.

### Changed

- Carries harness spec 1.0.1 (from LLeMbas CLI 1.2.0): a device links even before it allows any
  folder, and then says it allows none, so the web UI can tell that apart from a device that is
  not running.

## 1.1.0 — 2026-10-14

A new agent chat starts where you last worked, and more code that never ran is gone.

### Changed

- A new agent chat now starts in the directory you last worked in on the chosen
  device, rather than in the device's first allowed directory. The directory
  button opens a short list of the directories you have already used there,
  newest first, with "Browse…" at the bottom for the device's directory
  browser. On a device you have not used yet, no directory is chosen: the
  button goes straight to the browser, and the message is not sent until you
  pick one. Starting a chat inside a folder that names a directory still uses
  the folder's.

### Removed

- The server's own shell-integration code for the terminal panel, which never
  ran: a linked device's shell marks its own commands, and the panel already
  reads those marks itself. With it went the "last command" address the panel
  could never reach, and the fields of the terminal's opening message that were
  always empty or that nothing read. The terminal's Copy, Send and automatic
  modes work as before.
- The per-reply time, output and token checks for agent chats in the reply
  loop, which could no longer trigger since an agent chat's work moved to its
  device. The device enforces its own limits; the round ceiling for ordinary
  chats and helpers is unchanged.
- Unused helpers: four readers of the shared harness specification and a
  folder check the sidebar no longer calls.

## 1.0.1 — 2026-10-14

A clean-up release: code nothing reached any more is gone. Nothing changes in
use, and no stored data is touched.

### Removed

- Code left over from when an agent chat could run over SSH, which nothing
  reached any more: the executor interface and its request, result and listing
  types, the reply limits in the agent policy, and the terminal's SSH reader,
  re-keying and per-connection closing. Agent chats and their terminals run on
  linked devices, as before.
- Agent settings nothing read: the loopback switch, the command timeouts and
  output caps, the step, time and token budgets, the default allow and deny
  lists, the project listing and instructions budgets, the unfinished-plan
  nudge, background jobs and the terminal integration switch. Values already
  stored are ignored.
- The project-file half of the `@` picker, which was always empty, and the
  unused "open a file" dialog behind the canvas.
- Unused helpers across the services and models, and comments naming modules
  that no longer exist. The hint under "Most shells per person" now says what
  the setting holds open: a shell on the linked device.

## 1.0.0 — 2026-10-09

The first public release. A self-hosted web UI for language models: chats in
folders and a searchable library, tools and web search, agent chats on devices
linked through the LLeMbas CLI, accounts with credits and usage, and an
OpenAI-compatible API — packaged to run with Docker or as a system service.
