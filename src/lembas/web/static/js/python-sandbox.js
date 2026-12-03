/*
  Where Python runs for a page of this application: a sealed frame, never
  this page (js/python.js for the `python` tool, js/file-page.js for Run).

  Code a model wrote must not run with this page's authority -- a worker of
  this origin can ask this application for anything its person can. So the
  worker lives in a frame served under security/sealed.py's `runner_policy`:
  an opaque origin without the session cookie, which can ask for nothing but
  Pyodide's own files. This page hands the frame a call and reads back one
  answer, by `postMessage` only:

    * out -- {lembasPython: "run", request}, to a frame this script made;
    * in  -- "ready" and "result", taken only from that frame's own window
      and only with the opaque origin a sealed frame has; a result is read
      field by field, cut to the limits, and its files kept only where the
      call asked for that path.

  A call past its time, and Stop, end by removing the frame: the worker goes
  with it, whatever state the code left it in.

  window.lembasPythonSandbox(src, limits) -> { run(request, seconds), stop() }
*/
(function () {
  "use strict";

  function text(value, most) {
    return (typeof value === "string" ? value : value == null ? "" : String(value)).slice(0, most);
  }

  window.lembasPythonSandbox = function (src, limits) {
    var most = {
      output: Number(limits && limits.output_chars) || 20000,
      file: Number(limits && limits.file_bytes) || 0,
      files: Number(limits && limits.files_bytes) || 0,
    };
    var frame = null;
    var ready = null;
    var pending = null;

    function drop() {
      if (frame) frame.remove();
      frame = null;
      ready = null;
    }

    function settle(result) {
      if (!pending) return;
      var call = pending;
      pending = null;
      clearTimeout(call.timer);
      call.resolve(result);
    }

    function read(call, data) {
      var files = [];
      var room = most.files;
      (Array.isArray(data.files) ? data.files : []).slice(0, call.save.length).forEach(function (file) {
        if (!file || typeof file.path !== "string" || typeof file.content_b64 !== "string") return;
        if (call.save.indexOf(file.path) < 0) return;
        var bytes = Math.floor(file.content_b64.length * 3 / 4);
        if (bytes > most.file || bytes > room) return;
        room -= bytes;
        files.push({ path: file.path, content_b64: file.content_b64 });
      });
      return {
        stdout: text(data.stdout, most.output),
        result: data.result == null ? null : text(data.result, most.output),
        error: text(data.error, most.output),
        files: files,
      };
    }

    window.addEventListener("message", function (event) {
      /* Only the frame this script made, and only while it is the sealed
         document: an opaque origin says "null". */
      if (!frame || event.source !== frame.contentWindow || event.origin !== "null") return;
      var data = event.data;
      if (!data || typeof data !== "object") return;
      if (data.lembasPython === "ready") {
        if (ready) ready.open();
        return;
      }
      if (data.lembasPython !== "result" || !pending || data.call_id !== pending.id) return;
      settle(read(pending, data));
    });

    function open() {
      if (ready) return ready.promise;
      frame = document.createElement("iframe");
      /* The attribute as well as the frame's own policy: neither alone. */
      frame.setAttribute("sandbox", "allow-scripts");
      frame.setAttribute("aria-hidden", "true");
      frame.setAttribute("tabindex", "-1");
      frame.hidden = true;
      frame.setAttribute("data-python-frame", "");
      var entry = {};
      entry.promise = new Promise(function (resolve) { entry.open = resolve; });
      ready = entry;
      frame.src = src;
      document.body.appendChild(frame);
      return entry.promise;
    }

    function stopped(seconds) {
      return { stdout: "", result: null, error: "Stopped after " + seconds + " seconds.", files: [] };
    }

    return {
      /* `seconds` 0: no time limit (a person's own Run, which has Stop). */
      run: function (request, seconds) {
        return new Promise(function (resolve) {
          if (pending) settle(stopped(0));
          var id = String(request.call_id);
          var call = {
            id: id, resolve: resolve, timer: null,
            save: (Array.isArray(request.save) ? request.save : []).map(String),
          };
          pending = call;
          if (seconds > 0) {
            /* The frame ends the worker at `seconds`; this is the page's own
               word, a little later, for a frame that did not. */
            call.timer = setTimeout(function () {
              if (pending !== call) return;
              drop();
              settle(stopped(seconds));
            }, seconds * 1000 + 5000);
          }
          open().then(function () {
            if (pending !== call || !frame) return;
            /* "*" because an opaque origin has no name; the frame is ours. */
            frame.contentWindow.postMessage({
              lembasPython: "run",
              request: {
                call_id: id, code: String(request.code || ""), seconds: seconds,
                files: Array.isArray(request.files) ? request.files : [], save: call.save,
              },
            }, "*");
          });
        });
      },
      stop: function () {
        drop();
        settle({ stdout: "", result: null, error: "", files: [], stopped: true });
      },
      loaded: function () { return !!frame; },
    };
  };
})();
