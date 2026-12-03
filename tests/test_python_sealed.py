"""The `python` tool's code runs where it has no authority.

Pyodide gives Python everything a script has (`import js`). In a worker of
this application's own origin that was the person's session: code a model
wrote could ask for their chats, change their settings, make an API token. It
runs in a sealed frame now (`api/pyodide.py` `python_frame`,
`security/sealed.runner_policy`, `js/python-sandbox.js`, `js/python-frame.js`):
an origin of its own, no cookie, and a policy that lets it ask for nothing
but Pyodide's own files.

What is held here without a browser: the frame's headers and policy, that no
page script makes a worker of this origin any more, what each side of the
message takes, and the limits -- the server's own included. The last test is
the proof in a real Chromium, skipped where there is none.
"""

from __future__ import annotations

import asyncio
import base64
import contextlib
import hashlib
import json
import os
import re
import shutil

import pytest
from sqlalchemy import select

from lembas.db.models import User
from lembas.security import sealed
from lembas.services import fs, pages, pyodide_files, settings_store
from lembas.services import tools as tools_service
from lembas.services.tools import files as file_tools
from tests.conftest import script
from tests.test_pyodide_files import CONTENT, _downloader, _lock, fake_lock  # noqa: F401

CHROMIUM = shutil.which("chromium") or shutil.which("chromium-browser")
REQUIRED = bool(os.environ.get("CI") or os.environ.get("LEMBAS_REQUIRE_BROWSER"))


def _directives(policy: str) -> dict[str, list[str]]:
    out = {}
    for part in policy.split(";"):
        words = part.split()
        out[words[0]] = words[1:]
    return out


@pytest.fixture
def python_on(client, db, registered, fake_lock):  # noqa: F811
    asyncio.run(pyodide_files.download(_downloader(CONTENT)))
    settings_store.update(db, {"pyodide_enabled": True}, key=settings_store.GENERAL)
    db.commit()


# --- 1. The frame ------------------------------------------------------------------
def test_the_frame_is_an_origin_of_its_own_with_no_network(client, python_on):
    response = client.get("/python/frame")
    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["referrer-policy"] == "no-referrer"
    policy = _directives(response.headers["content-security-policy"])
    # Scripts, and nothing that would make it this application's origin.
    assert policy["sandbox"] == ["allow-scripts"]
    assert policy["default-src"] == ["'none'"]
    # It may ask for Pyodide's files under their one address, and nothing else.
    files = "http://testserver/vendor/pyodide/9.9.9/"
    assert policy["connect-src"] == [files]
    # The worker is a data: address: Chromium will not start a module worker
    # from a blob: made in an opaque origin, and Pyodide needs a module one.
    assert policy["worker-src"] == ["data:"]
    assert policy["child-src"] == ["data:"]
    assert policy["frame-ancestors"] == ["'self'"]
    for closed in ("frame-src", "object-src", "form-action", "base-uri", "img-src", "style-src"):
        assert policy[closed] == ["'none'"], closed
    scripts = policy["script-src"]
    assert files in scripts
    assert "'unsafe-inline'" not in scripts and "'self'" not in scripts
    assert not any(word in ("*", "https:", "http:", "data:", "blob:") for word in scripts)
    # The one inline script is the one whose hash the policy names.
    inline = re.findall(r"<script>(.*?)</script>", response.text, re.S)
    assert len(inline) == 1
    digest = base64.b64encode(hashlib.sha256(inline[0].encode()).digest()).decode()
    assert f"'sha256-{digest}'" in scripts


def test_the_frame_holds_nothing_of_anybodys(client, python_on, registered):
    """The same document for every chat and person: the code and the files
    come by message. Nothing in it is a cookie's worth."""
    text = client.get("/python/frame").text
    assert registered["email"] not in text and registered["name"] not in text
    assert client.cookies.get("lembas_session") not in text
    config = json.loads(re.search(r'id="config">(.*?)</script>', text, re.S).group(1))
    assert set(config) == {"index", "worker", "limits"}
    assert config["index"] == "http://testserver/vendor/pyodide/9.9.9/"
    assert "loadPyodide" in config["worker"]
    assert config["limits"]["file_bytes"] == file_tools.PYTHON_FILE_BYTES
    # No `<` of the worker's text can end the block it is carried in.
    block = re.search(r'id="config">(.*?)</script>', text, re.S).group(1)
    assert "<" not in block


def test_the_frame_is_served_only_where_python_is_on(client, db, registered, fake_lock):  # noqa: F811
    assert client.get("/python/frame").status_code == 409
    asyncio.run(pyodide_files.download(_downloader(CONTENT)))
    assert client.get("/python/frame").status_code == 409  # fetched, not switched on
    client.cookies.clear()
    assert client.get("/python/frame", follow_redirects=False).status_code in (303, 307, 401)


@pytest.mark.parametrize(
    "host", ["evil.test; script-src *", "a b", "x/y", "näme.test".encode()]
)
def test_a_host_that_is_not_a_host_never_reaches_the_policy(client, python_on, host):
    response = client.get("/python/frame", headers={"x-forwarded-host": host})
    assert response.status_code == 400


def test_the_policy_names_the_address_the_browser_used(client, python_on):
    response = client.get(
        "/python/frame",
        headers={"x-forwarded-host": "chat.example.org", "x-forwarded-proto": "https"},
    )
    policy = _directives(response.headers["content-security-policy"])
    assert policy["connect-src"] == ["https://chat.example.org/vendor/pyodide/9.9.9/"]


def test_pyodides_files_can_be_read_by_a_frame_without_an_origin(client, python_on):
    response = client.get("/vendor/pyodide/9.9.9/pyodide.mjs", headers={"origin": "null"})
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "*"
    assert "access-control-allow-credentials" not in response.headers
    assert "set-cookie" not in response.headers


def test_the_runner_policy_is_the_sealed_one_made_tighter():
    runner = _directives(sealed.runner_policy("https://a.test", "/vendor/pyodide/1/", "sha256-x"))
    ordinary = _directives(sealed.policy())
    assert "allow-same-origin" not in runner["sandbox"]
    assert set(runner["sandbox"]) < set(ordinary["sandbox"])
    assert runner["webrtc"] == ordinary["webrtc"] == ["'block'"]


# --- 2. No worker of this origin ---------------------------------------------------
def test_no_page_script_makes_a_worker_for_python():
    """The flaw was `new Worker(...)` on the chat's page and the file page."""
    for name in ("python.js", "file-page.js", "python-sandbox.js"):
        assert "new Worker" not in script(name), name
        assert "python-worker.js" not in script(name) or name == "file-page.js", name
    assert "new Worker(" in script("python-frame.js")
    frame = script("python-frame.js")
    assert '"data:text/javascript' in frame and "createObjectURL" not in frame
    assert '{ type: "module" }' in frame
    assert "window.lembasPythonSandbox(" in script("python.js")
    assert "window.lembasPythonSandbox(" in script("file-page.js")


def test_the_pages_load_the_sandbox_and_name_no_worker(client, db, python_on, make_chat):
    owner = db.scalars(select(User)).first()
    home = fs.ensure_home(db, owner).path
    fs.write(fs.view(db, owner), f"{home}/sum.py", b"print(1 + 1)\n")
    db.commit()
    chat = client.get(f"/chat/{make_chat()}").text
    file_page = client.get("/files/view", params={"path": f"{home}/sum.py"}).text
    for page in (chat, file_page):
        assert "js/python-sandbox.js" in page
        assert "python-worker.js" not in page
        assert "/vendor/pyodide/" not in page
    assert 'data-frame-src="/python/frame"' in chat
    assert 'data-run-frame="/python/frame"' in file_page


# --- 3. What each side takes -------------------------------------------------------
def test_the_page_takes_only_its_own_sealed_frames_word():
    js = script("python-sandbox.js")
    listener = js[js.index('window.addEventListener("message"') :][:900]
    # Its own frame's window, and the origin only a sealed document has.
    assert "event.source !== frame.contentWindow" in listener
    assert 'event.origin !== "null"' in listener
    assert listener.index("event.source") < listener.index("event.data")
    assert "data.call_id !== pending.id" in listener
    # The frame is sandboxed by its attribute as well as its own policy.
    assert 'frame.setAttribute("sandbox", "allow-scripts")' in js
    assert "allow-same-origin" not in js
    # A result is rebuilt field by field, never passed on as it came.
    read = js[js.index("function read(") : js.index('window.addEventListener("message"')]
    assert "call.save.indexOf(file.path) < 0" in read
    assert "text(data.stdout, most.output)" in read
    assert "settle(read(pending, data))" in js
    # Past its time, the frame goes, and the worker with it.
    late = js[js.index("call.timer = setTimeout") :][:200]
    assert "drop();" in late


def test_the_frame_takes_only_its_parents_word_and_ends_a_late_worker():
    js = script("python-frame.js")
    listener = js[js.index('window.addEventListener("message"') :]
    assert "event.source !== window.parent" in listener
    assert listener.index("event.source") < listener.index("event.data")
    assert 'data.lembasPython !== "run"' in listener
    late = js[js.index("current.timer = setTimeout") :][:300]
    assert "worker.terminate()" in late
    # Nothing it is handed is fetched, and it asks this application nothing.
    assert "fetch(" not in js and "XMLHttpRequest" not in js
    assert "fetch(" not in script("python-sandbox.js")
    # The worker gets the files as bytes in the message.
    worker = script("python-worker.js")
    assert "py.FS.writeFile(file.path, b64ToBytes(file.content_b64))" in worker
    assert "fetch(" not in worker


# --- 4. The server's own limits ----------------------------------------------------
def _context(chat_id: str, user_id: str):
    return tools_service.ToolContext(owner_id=user_id, chat_id=chat_id, display=True, message_id="")


async def _answered(db, chat_id, user_id, args: dict, result: dict):
    task = asyncio.create_task(
        tools_service.run_tool(_context(chat_id, user_id), "python", json.dumps(args))
    )
    pages.announce(chat_id, "page-0001", {"python"})
    request = await pages.take(chat_id, "page-0001", timeout=3)
    assert pages.answer(chat_id, "page-0001", request["call_id"], result)
    return request, await asyncio.wait_for(task, 5)


async def test_an_answer_is_cut_to_the_limits_whatever_the_page_sent(db, user_id, make_chat):
    chat_id = make_chat()
    huge = "x" * (file_tools.PYTHON_OUTPUT_CHARS * 3)
    _request, outcome = await _answered(
        db, chat_id, user_id, {"code": "1"}, {"stdout": "", "result": huge, "error": huge}
    )
    assert len(outcome.content) < file_tools.PYTHON_OUTPUT_CHARS * 2 + 100


async def test_a_file_is_saved_only_where_asked_and_only_within_its_size(
    db, user_id, make_chat, monkeypatch
):
    chat_id = make_chat()
    owner = db.get(User, user_id)
    home = fs.ensure_home(db, owner).path
    db.commit()
    monkeypatch.setattr(file_tools, "PYTHON_FILE_BYTES", 64)
    small = base64.b64encode(b"ok").decode()
    large = base64.b64encode(b"y" * 200).decode()
    request, outcome = await _answered(
        db, chat_id, user_id,
        {"code": "1", "save": [f"{home}/a.txt", f"{home}/b.txt"]},
        {"files": [
            {"path": f"{home}/a.txt", "content_b64": small},
            {"path": f"{home}/b.txt", "content_b64": large},
            {"path": f"{home}/never-asked.txt", "content_b64": small},
            "not a file",
        ]},
    )
    assert request["save"] == [f"{home}/a.txt", f"{home}/b.txt"]
    assert outcome.event["saved"] == [f"{home}/a.txt"]
    assert "b.txt was not saved" in outcome.content
    view = fs.view(db, owner)
    assert fs.read(view, f"{home}/a.txt") == b"ok"
    for never in ("b.txt", "never-asked.txt"):
        with pytest.raises(fs.FsError):
            fs.stat(view, f"{home}/{never}")


async def test_a_file_that_is_not_base64_is_not_saved(db, user_id, make_chat):
    chat_id = make_chat()
    owner = db.get(User, user_id)
    home = fs.ensure_home(db, owner).path
    db.commit()
    _request, outcome = await _answered(
        db, chat_id, user_id,
        {"code": "1", "save": [f"{home}/c.txt"]},
        {"files": [{"path": f"{home}/c.txt", "content_b64": "not base64!"}]},
    )
    assert outcome.event["saved"] == []
    assert "c.txt was not saved" in outcome.content


def test_the_model_is_still_told_it_has_no_network():
    """The description's sentence, which the frame's policy now makes true."""
    from pathlib import Path

    import lembas

    spec = Path(lembas.__file__).resolve().parent / "harness_spec" / "tools" / "python.json"
    assert "no network" in spec.read_text(encoding="utf-8").lower()


# --- 5. In a browser ---------------------------------------------------------------
# Pyodide is 13 MB and is not in the repository, so the frame is given a
# stand-in that does what Pyodide's `js` module lets Python do: run the text
# as a script in the worker's own scope. What the test proves is about where
# that scope is, which is the same for the real thing.
STAND_IN = b"""
export async function loadPyodide(options) {
  await (await fetch(options.indexURL + "pyodide-lock.json")).text();
  return {
    setStdout() {}, setStderr() {},
    FS: { mkdir() {}, writeFile() {}, readFile() { throw new Error("none"); } },
    runPythonAsync: async (code) => (0, eval)(code),
  };
}
"""
PROBE = """(async () => {
  const out = [];
  for (const [name, url, how] of [
    ["settings", "%(base)s/settings", {credentials: "include"}],
    ["token", "%(base)s/api/tokens", {method: "POST", credentials: "include"}],
    ["blind", "%(base)s/settings", {mode: "no-cors", credentials: "include"}],
    ["relative", "/settings", {}],
    ["elsewhere", "http://127.0.0.1:9/", {mode: "no-cors"}],
  ]) {
    try { const r = await fetch(url, how); out.push(name + "=" + r.status); }
    catch (e) { out.push(name + "=refused"); }
  }
  out.push("cookie=" + (typeof document === "undefined" ? "none" : document.cookie));
  out.push("origin=" + self.origin);
  return out.join(" ");
})()"""


@pytest.mark.slow
@pytest.mark.skipif(not CHROMIUM and not REQUIRED, reason="needs a Chromium to prove it in")
def test_in_a_browser_the_code_cannot_reach_this_application(client, db, registered, monkeypatch):
    if not CHROMIUM:
        pytest.fail("no Chromium on PATH, and this run requires the browser tests")
    from tests.test_show_in_chat_browser import Site, _browser_class

    content = {**CONTENT, "pyodide.mjs": STAND_IN}
    monkeypatch.setattr(pyodide_files, "lock", lambda: _lock(content))
    pyodide_files.forget()
    asyncio.run(pyodide_files.download(_downloader(content)))
    settings_store.update(db, {"pyodide_enabled": True}, key=settings_store.GENERAL)
    owner = db.scalars(select(User)).first()
    home = fs.ensure_home(db, owner).path

    from lembas.main import app

    site = Site(app)
    browser = None
    try:
        fs.write(fs.view(db, owner), f"{home}/probe.py", (PROBE % {"base": site.base}).encode())
        db.commit()
        browser = _browser_class()(width=1280, height=900)
        browser.call("Network.setCookie", name="lembas_session",
                     value=client.cookies.get("lembas_session"), url=site.base)
        from urllib.parse import quote

        browser.call("Page.navigate",
                     url=f"{site.base}/files/view?path={quote(home + '/probe.py')}&run=1")
        browser.wait_for("document.readyState === 'complete'", timeout=30)
        said = "document.querySelector('[data-run-out]').textContent"
        browser.wait_for(f"/origin=/.test({said})", timeout=60, what="the run's answer")
        answer = browser.js(said)
        # The control: this page, with the person's cookie, does reach it.
        assert browser.js(
            "fetch('/settings').then(function(r){window.__control=r.status})"
            " && new Promise(function(r){setTimeout(function(){r(window.__control)},1500)})"
        ) in (200, None)
        browser.wait_for("window.__control === 200", timeout=10, what="the control")
        # The code: every way of asking is refused, and it is nobody here.
        for name in ("settings", "token", "blind", "relative", "elsewhere"):
            assert f"{name}=refused" in answer, answer
        assert "cookie=none" in answer and "origin=null" in answer, answer
        # And nothing of it arrived: the only /settings asked was the control's.
        assert site.count("/settings") == 1, site.asked
        assert site.count("/api/tokens") == 0
        # It did load what Pyodide needs, from the one address it may.
        assert site.count("/vendor/pyodide/9.9.9/pyodide-lock.json") == 1
        frame = "document.querySelector('iframe[data-python-frame]')"
        assert browser.js(f"{frame}.getAttribute('sandbox')") == "allow-scripts"
    finally:
        if browser is not None:
            with contextlib.suppress(Exception):
                browser.close()
        site.close()
        pyodide_files.forget()
