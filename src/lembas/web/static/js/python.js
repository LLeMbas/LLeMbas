/*
  The `python` tool's runner, on a chat page (api/pyodide.py, services/pages.py).

  Loaded only on a chat whose instance has Python switched on and Pyodide
  vendored. The page says it can run Python (announce, and again every 20
  seconds), takes the chat's calls by long poll, hands each to the sealed
  frame (js/python-sandbox.js) and answers with what it printed, its last
  value, an error, and the files it was asked to save. A call that runs past
  its time is ended by ending the frame.

  **The code never runs on this page or in a worker of it.** A model wrote
  it, and a worker of this origin could ask this application for anything
  its person can. It runs in a frame with an origin of its own, no cookie and
  no network; this script is the only thing that talks to this chat's routes,
  and it sends them what the frame answered, read field by field.
*/
(function () {
  "use strict";
  var root = document.querySelector("[data-python-runner]");
  if (!root) return;
  var chat = root.dataset.chatId;
  var frameSrc = root.dataset.frameSrc;
  if (!chat || !frameSrc || !window.lembasPythonSandbox) return;
  var sandbox = window.lembasPythonSandbox(frameSrc, {
    output_chars: Number(root.dataset.outputChars),
    file_bytes: Number(root.dataset.fileBytes),
    files_bytes: Number(root.dataset.filesBytes),
  });

  var page = Array.prototype.map.call(crypto.getRandomValues(new Uint8Array(12)), function (b) {
    return ("0" + b.toString(16)).slice(-2);
  }).join("");
  var base = "/chat/" + encodeURIComponent(chat) + "/page/";
  var stopped = false;

  function post(path, body) {
    return fetch(base + path, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      credentials: "same-origin",
      body: JSON.stringify(body),
    });
  }

  function announce() {
    if (stopped) return;
    post("announce", { page_id: page }).catch(function () {});
  }

  function run(request) {
    var limits = request.limits || {};
    var seconds = Math.max(1, Number(limits.seconds) || 30);
    return sandbox.run(request, seconds).then(function (result) {
      var cap = Number(limits.output_chars) || 20000;
      return { stdout: result.stdout.slice(0, cap), result: result.result,
               error: result.error, files: result.files };
    });
  }

  /* One loop at a time, and it can be started again: a page put away and
     brought back (the back/forward cache) had stopped for good, and from then
     on the chat in front of the person "had no page". */
  var looping = false;
  var retryIn = 2000;

  function again(after) {
    looping = false;
    if (stopped) return;
    setTimeout(loop, after);
  }

  function loop() {
    if (stopped || looping) return;
    looping = true;
    fetch(base + "take?page=" + page, { credentials: "same-origin" })
      .then(function (response) {
        if (response.status === 200) return response.json();
        if (response.status === 204) return null;
        if (response.status === 410) {
          /* The server does not know this page (it restarted, or forgot a tab
             that was asleep): say so again, then ask -- after a moment, not at
             once, or this is a loop as fast as the network. */
          announce();
          var gone = new Error("unknown page");
          gone.unknown = true;
          throw gone;
        }
        throw new Error("take " + response.status);
      })
      .then(function (request) {
        retryIn = 2000;
        if (!request) return null;
        return run(request).then(function (result) {
          return post("answer", { page_id: page, call_id: request.call_id, result: result });
        });
      })
      .then(function () { again(0); })
      .catch(function (error) {
        var wait = error && error.unknown ? 2000 : retryIn;
        if (!(error && error.unknown)) retryIn = Math.min(retryIn * 2, 30000);
        again(wait);
      });
  }

  function start() {
    stopped = false;
    announce();
    loop();
  }

  start();
  /* A browser slows a background tab's timers, down to one a minute; the
     server allows for that (`pages.TTL`), and the long poll itself counts as a
     sign of life. */
  setInterval(announce, 20000);

  window.addEventListener("pagehide", function () {
    stopped = true;
    try {
      navigator.sendBeacon(base + "withdraw", new Blob([JSON.stringify({ page_id: page })],
        { type: "application/json" }));
    } catch (error) { /* the server forgets a silent page after a while anyway */ }
  });
  /* Shown again -- restored by Back from the cache, where `pagehide` had
     withdrawn it and nothing announced it again -- or brought to the front
     after a while in the background: attached again at once. */
  window.addEventListener("pageshow", start);
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "visible") start();
  });
})();
