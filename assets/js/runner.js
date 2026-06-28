/* runner.js — runs Python right inside the browser.

   How it works (you don't need to understand this to learn Python!):
   - The first time you press "Run", we download "Pyodide" — a real Python
     interpreter compiled to run in the browser. That download is ~10 MB and
     needs the internet, but it only happens ONCE per page visit.
   - After that, every "Run" is instant and works by capturing whatever your
     program prints and showing it in the little black "output" box.
   - input() works too: it pops up a box for you to type an answer.

   Reading the lessons and the code never needs the internet — only the in-page
   "Run" button does. (You can always run the real .py files on your own
   computer with:  py filename.py)
*/
(function () {
  "use strict";

  // Pin a specific Pyodide version so the site keeps working the same way.
  var PYODIDE_VERSION = "0.26.4";
  var PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v" + PYODIDE_VERSION + "/full/";

  var loadingPromise = null; // shared so we only load Python once

  // Load the Pyodide <script>, then boot the interpreter. Returns a promise
  // that resolves to the ready-to-use pyodide object.
  function ensurePyodide(onProgress) {
    if (loadingPromise) return loadingPromise;

    loadingPromise = new Promise(function (resolve, reject) {
      if (onProgress) onProgress("Downloading Python… (one-time, needs internet)");
      var script = document.createElement("script");
      script.src = PYODIDE_URL + "pyodide.js";
      script.onload = function () {
        if (onProgress) onProgress("Starting Python…");
        window.loadPyodide({ indexURL: PYODIDE_URL })
          .then(function (py) {
            // Replace input() with a version that asks the user with a popup
            // box and echoes what they typed into the output (like a terminal).
            py.runPython([
              "import builtins",
              "def __web_input(prompt=''):",
              "    import js",
              "    answer = js.window.prompt(str(prompt))",
              "    if answer is None:",
              "        answer = ''",
              "    print(str(prompt) + str(answer))",
              "    return str(answer)",
              "builtins.input = __web_input"
            ].join("\n"));
            resolve(py);
          })
          .catch(reject);
      };
      script.onerror = function () {
        reject(new Error("Could not download Python. Check your internet connection."));
      };
      document.head.appendChild(script);
    });
    return loadingPromise;
  }

  // Build (or reuse) the black output box that sits under a code block.
  function getOutputBox(afterEl) {
    var existing = afterEl.nextElementSibling;
    if (existing && existing.classList.contains("output")) {
      return existing.querySelector(".out-body");
    }
    var box = document.createElement("div");
    box.className = "output";

    var head = document.createElement("div");
    head.className = "out-head";
    head.appendChild(document.createTextNode("▶ Output"));
    var spacer = document.createElement("span"); spacer.className = "spacer"; head.appendChild(spacer);
    var clear = document.createElement("button");
    clear.className = "code-btn copy";
    clear.style.fontSize = ".7rem"; clear.style.padding = "2px 9px";
    clear.textContent = "clear";
    clear.addEventListener("click", function () { box.remove(); });
    head.appendChild(clear);

    var body = document.createElement("pre");
    body.className = "out-body";

    box.appendChild(head);
    box.appendChild(body);
    afterEl.parentNode.insertBefore(box, afterEl.nextSibling);
    return body;
  }

  // Trim Pyodide's internal frames so error messages stay friendly.
  function cleanError(message) {
    var lines = String(message).split("\n");
    var keep = lines.filter(function (l) {
      return l.indexOf("/lib/python") === -1 &&
             l.indexOf("pyodide") === -1 &&
             l.indexOf("_pyodide") === -1;
    });
    return keep.join("\n").trim() || String(message);
  }

  // Run one piece of Python. `code` is the source, `btn` is the Run button,
  // `anchorEl` is the element the output box should appear after.
  function run(code, btn, anchorEl) {
    var body = getOutputBox(anchorEl);
    body.className = "out-body";
    body.textContent = "";

    function status(text) { body.className = "out-body"; body.textContent = text; }

    if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = "Running…"; }

    ensurePyodide(status)
      .then(function (py) {
        body.className = "out-body";
        body.textContent = "";
        // Send everything the program prints straight into the output box.
        py.setStdout({ batched: function (s) { body.textContent += s + "\n"; } });
        py.setStderr({ batched: function (s) { body.textContent += s + "\n"; } });

        var ns = py.toPy({}); // fresh, empty variable space for each run
        return py.runPythonAsync(code, { globals: ns })
          .then(function () {
            if (body.textContent === "") body.textContent = "(your program ran — it didn't print anything)";
            ns.destroy();
          })
          .catch(function (err) {
            body.className = "out-body err";
            body.textContent = cleanError(err.message || err);
            try { ns.destroy(); } catch (e) {}
          });
      })
      .catch(function (err) {
        body.className = "out-body err";
        body.textContent = (err && err.message) ? err.message : String(err);
      })
      .then(function () {
        if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label || "▶ Run"; }
      });
  }

  window.PyRunner = { run: run, ensurePyodide: ensurePyodide };
})();
