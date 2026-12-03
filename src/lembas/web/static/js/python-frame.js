/*
  Inside the sealed frame Python runs in (api/pyodide.py `python_frame`,
  security/sealed.py `runner_policy`). This document is an opaque origin: it
  holds no cookie of this application, and its policy lets it ask for nothing
  but Pyodide's own files. The worker is made here, from the text this page
  was served with, so the code a model wrote runs with this frame's lack of
  authority and not the application's.

  In: one kind of message, from the page that framed this one and from
  nobody else -- {lembasPython: "run", request: {call_id, code, files, save}}.
  Out: {lembasPython: "ready"} once, and {lembasPython: "result", ...} for the
  call that is running, cut to the limits this page was served with. A call
  that runs past its time ends with its worker. The worker is told nothing of
  where it is but where Pyodide's files are.
*/
(function () {
  "use strict";
  var config;
  try {
    config = JSON.parse(document.getElementById("config").textContent);
  } catch (error) {
    return;
  }
  var limits = config.limits || {};
  var worker = null;
  var source = null;
  var current = null;

  function tell(message) {
    /* "*" because the answer is only what the code printed, and the policy's
       frame-ancestors lets only this application be the parent. */
    window.parent.postMessage(message, "*");
  }

  function text(value, most) {
    return (typeof value === "string" ? value : value == null ? "" : String(value)).slice(0, most);
  }

  function fresh() {
    if (worker) worker.terminate();
    /* A data: address, not a blob: one. Pyodide needs a module worker, and
       Chromium refuses a module worker from a blob: made in an opaque origin
       ("Refused to cross-origin redirects of the top-level worker script"):
       such a blob's origin is a new opaque one each time it is compared. A
       data: worker has an origin of its own and takes this frame's policy. */
    if (!source) source = "data:text/javascript;charset=utf-8," + encodeURIComponent(config.worker);
    worker = new Worker(source, { type: "module" });
    worker.onmessage = fromWorker;
    worker.onerror = function (event) {
      finish({ error: "Python could not start: " + text(event && event.message, 500) });
      worker = null;
    };
    worker.postMessage({ type: "init", indexURL: config.index });
    return worker;
  }

  function finish(result) {
    if (!current) return;
    var call = current;
    current = null;
    clearTimeout(call.timer);
    var files = [];
    var room = limits.files_bytes;
    (Array.isArray(result.files) ? result.files : []).slice(0, call.save.length).forEach(function (file) {
      if (!file || typeof file.path !== "string" || typeof file.content_b64 !== "string") return;
      if (call.save.indexOf(file.path) < 0) return;
      /* Four characters of base64 are three bytes. */
      var bytes = Math.floor(file.content_b64.length * 3 / 4);
      if (bytes > limits.file_bytes || bytes > room) return;
      room -= bytes;
      files.push({ path: file.path, content_b64: file.content_b64 });
    });
    tell({
      lembasPython: "result",
      call_id: call.id,
      stdout: text(result.stdout, limits.output_chars),
      result: result.result == null ? null : text(result.result, limits.output_chars),
      error: text(result.error, limits.output_chars),
      files: files,
    });
  }

  function fromWorker(event) {
    var data = event.data;
    if (!data || typeof data !== "object" || data.type !== "result") return;
    if (!current || data.call_id !== current.id) return;
    finish(data);
  }

  function run(request) {
    if (current) return;
    var id = text(request.call_id, 128);
    var save = (Array.isArray(request.save) ? request.save : []).filter(function (path) {
      return typeof path === "string";
    });
    var seconds = Number(request.seconds);
    current = { id: id, save: save, timer: null };
    if (isFinite(seconds) && seconds > 0) {
      current.timer = setTimeout(function () {
        if (!current || current.id !== id) return;
        if (worker) worker.terminate();
        worker = null;
        finish({ error: "Stopped after " + Math.round(seconds) + " seconds." });
      }, seconds * 1000);
    }
    (worker || fresh()).postMessage({
      type: "run",
      request: { call_id: id, code: text(request.code, limits.code_chars),
                 files: Array.isArray(request.files) ? request.files : [], save: save },
    });
  }

  window.addEventListener("message", function (event) {
    if (event.source !== window.parent) return;
    var data = event.data;
    if (!data || typeof data !== "object" || data.lembasPython !== "run") return;
    if (!data.request || typeof data.request !== "object") return;
    run(data.request);
  });

  tell({ lembasPython: "ready" });
})();
