/* playground.js — wires the free-typing editor to the in-browser Python runner. */
(function () {
  "use strict";
  var editor = document.getElementById("editor");
  var runBtn = document.getElementById("run");
  var resetBtn = document.getElementById("reset");
  var card = document.querySelector(".play-card");
  if (!editor || !runBtn) return;

  var starter = editor.value; // remember the example so "Reset" can restore it

  function run() {
    if (window.PyRunner) window.PyRunner.run(editor.value, runBtn, card);
  }

  runBtn.addEventListener("click", run);

  resetBtn.addEventListener("click", function () {
    editor.value = starter;
    var out = card.nextElementSibling;
    if (out && out.classList && out.classList.contains("output")) out.remove();
    editor.focus();
  });

  // Tab inserts 4 spaces instead of leaving the box.
  editor.addEventListener("keydown", function (e) {
    if (e.key === "Tab") {
      e.preventDefault();
      var start = editor.selectionStart, end = editor.selectionEnd;
      editor.value = editor.value.slice(0, start) + "    " + editor.value.slice(end);
      editor.selectionStart = editor.selectionEnd = start + 4;
    } else if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      run();
    }
  });
})();
