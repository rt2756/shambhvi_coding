/* Coding — loads chapter-per-file Markdown and renders collapsible panels.
   Same engine as the Maths notes site, chosen by the #app element's data-* attributes:
     data-content-dir   where the manifest + .md files live (e.g. content/python/)
     data-mode          "notes" (lesson chapters) or "questions" (practice cards)
   Content lives in <content-dir>/<chapter>.md, listed in <content-dir>/manifest.json.
   The extra trick here: every ```python code block becomes a RUNNABLE block with a
   "▶ Run" button (powered by assets/js/runner.js) and gets gentle syntax colours.
   No build step: the browser fetches the files and renders them with marked. */
(function () {
  "use strict";

  var DEFAULT_DIR = "content/python/";

  // "🚀 Getting started" -> "getting-started"
  function slugify(text) {
    return text.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  }

  function esc(s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  /* ------------------------------------------------------------------ *
   * Tiny Python syntax highlighter (keywords, strings, comments, …).   *
   * It walks the code once, so it never breaks on already-coloured     *
   * pieces — strings and comments are matched whole, first.            *
   * ------------------------------------------------------------------ */
  var PY_KEYWORDS = {};
  ("False None True and as assert async await break class continue def del elif " +
   "else except finally for from global if import in is lambda nonlocal not or " +
   "pass raise return try while with yield").split(" ").forEach(function (k) { PY_KEYWORDS[k] = 1; });

  var PY_BUILTINS = {};
  ("print input len range int float str bool list dict tuple set type abs round " +
   "min max sum sorted reversed enumerate zip map filter open ord chr isinstance " +
   "format bin hex").split(" ").forEach(function (k) { PY_BUILTINS[k] = 1; });

  var TOKEN_RE = /("""[\s\S]*?"""|'''[\s\S]*?'''|[rbfRBF]{0,2}"(?:\\.|[^"\\\n])*"|[rbfRBF]{0,2}'(?:\\.|[^'\\\n])*'|#[^\n]*|\b\d+\.?\d*\b|\b[A-Za-z_]\w*\b)/g;

  function highlightPython(code) {
    var out = "", last = 0, m;
    TOKEN_RE.lastIndex = 0;
    while ((m = TOKEN_RE.exec(code))) {
      out += esc(code.slice(last, m.index));
      var t = m[0], cls = null;
      if (t[0] === "#") cls = "tok-com";
      else if (/^[rbfRBF]{0,2}['"]/.test(t)) cls = "tok-str";
      else if (/^\d/.test(t)) cls = "tok-num";
      else if (PY_KEYWORDS[t]) cls = "tok-kw";
      else if (PY_BUILTINS[t]) cls = "tok-builtin";
      else {
        // a name directly followed by "(" is a function being called/defined
        var rest = code.slice(TOKEN_RE.lastIndex);
        if (/^\s*\(/.test(rest)) cls = "tok-fn";
      }
      out += cls ? '<span class="' + cls + '">' + esc(t) + "</span>" : esc(t);
      last = TOKEN_RE.lastIndex;
    }
    out += esc(code.slice(last));
    return out;
  }

  /* Turn every <pre><code> block into a styled card. Python blocks also get a
     "▶ Run" button wired to the in-browser runner. An optional first line
     "# file: name.py" sets the little filename label and is hidden from the code. */
  function enhanceCodeBlocks(root) {
    var blocks = root.querySelectorAll("pre > code");
    Array.prototype.forEach.call(blocks, function (codeEl) {
      var pre = codeEl.parentNode;
      var className = codeEl.className || "";
      var isPython = /language-(python|py)\b/.test(className) || className === "";
      var src = codeEl.textContent.replace(/\n+$/, "");

      var fname = isPython ? "python" : (className.replace(/.*language-/, "") || "text");
      var firstNL = src.indexOf("\n");
      var firstLine = firstNL === -1 ? src : src.slice(0, firstNL);
      if (/^#\s*file:/i.test(firstLine)) {
        fname = firstLine.replace(/^#\s*file:\s*/i, "").trim();
        src = src.slice(firstNL + 1).replace(/^\n+/, "");
      }

      var card = document.createElement("div");
      card.className = "code-block";

      var bar = document.createElement("div");
      bar.className = "code-bar";
      bar.innerHTML = '<span class="dot r"></span><span class="dot y"></span><span class="dot g"></span>' +
                      '<span class="fname">' + esc(fname) + "</span><span class=\"spacer\"></span>";

      var copyBtn = document.createElement("button");
      copyBtn.className = "code-btn copy";
      copyBtn.textContent = "Copy";
      copyBtn.addEventListener("click", function () {
        var done = function () { copyBtn.textContent = "Copied!"; setTimeout(function () { copyBtn.textContent = "Copy"; }, 1200); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(src).then(done, done);
        else done();
      });

      // render the (cleaned) code with highlighting
      var newCode = document.createElement("code");
      newCode.innerHTML = highlightPython(src);
      var newPre = document.createElement("pre");
      newPre.appendChild(newCode);

      if (isPython) {
        var runBtn = document.createElement("button");
        runBtn.className = "code-btn run";
        runBtn.textContent = "▶ Run";
        runBtn.addEventListener("click", function () {
          if (window.PyRunner) window.PyRunner.run(src, runBtn, card);
        });
        bar.appendChild(runBtn);
      }
      bar.appendChild(copyBtn);

      card.appendChild(bar);
      card.appendChild(newPre);
      pre.parentNode.replaceChild(card, pre);
    });
  }

  // GitHub-style alert types -> our .box callout styles + labels.
  var ALERTS = {
    TIP:       { cls: "tip",  label: "💡 Tip" },
    WARNING:   { cls: "warn", label: "⚠️ Watch out" },
    CAUTION:   { cls: "warn", label: "⚠️ Watch out" },
    NOTE:      { cls: "note", label: "📘 Note" },
    IMPORTANT: { cls: "eg",   label: "📝 Example" }
  };
  var ALERT_RE  = /^\s*\[!(TIP|WARNING|CAUTION|NOTE|IMPORTANT)\]\s*/;
  var ANSWER_RE = /^\s*\[!ANSWER\]\s*/;

  function stripMarker(el, re) {
    var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    var node = walker.nextNode();
    while (node && node.nodeValue.trim() === "") node = walker.nextNode();
    if (node) node.nodeValue = node.nodeValue.replace(re, "");
  }

  function upgradeCallouts(root) {
    var quotes = root.querySelectorAll("blockquote");
    for (var i = 0; i < quotes.length; i++) {
      var bq = quotes[i];
      var match = (bq.textContent || "").match(ALERT_RE);
      if (!match) continue;
      var spec = ALERTS[match[1]];

      var box = document.createElement("div");
      box.className = "box " + spec.cls;
      while (bq.firstChild) box.appendChild(bq.firstChild);
      stripMarker(box, ALERT_RE);

      var label = document.createElement("span");
      label.className = "label";
      label.textContent = spec.label;
      box.insertBefore(label, box.firstChild);

      bq.parentNode.replaceChild(box, bq);
    }
  }

  function upgradeAnswers(root) {
    var quotes = root.querySelectorAll("blockquote");
    for (var i = 0; i < quotes.length; i++) {
      var bq = quotes[i];
      if (!ANSWER_RE.test(bq.textContent || "")) continue;

      var details = document.createElement("details");
      details.className = "answer";
      var summary = document.createElement("summary");
      summary.textContent = "Show answer";
      details.appendChild(summary);

      var body = document.createElement("div");
      body.className = "answer-body";
      while (bq.firstChild) body.appendChild(bq.firstChild);
      stripMarker(body, ANSWER_RE);
      details.appendChild(body);

      bq.parentNode.replaceChild(details, bq);
    }
  }

  // questions/practice mode: split a chapter body into numbered cards on "---".
  function toQuestionCards(body) {
    var chunks = [[]];
    Array.prototype.forEach.call(body.childNodes, function (node) {
      if (node.nodeType === 1 && node.tagName === "HR") chunks.push([]);
      else chunks[chunks.length - 1].push(node);
    });

    chunks = chunks.filter(function (nodes) {
      return nodes.some(function (n) {
        return n.nodeType === 1 || (n.nodeType === 3 && n.nodeValue.trim() !== "");
      });
    });

    var frag = document.createDocumentFragment();
    chunks.forEach(function (nodes, i) {
      var card = document.createElement("div");
      card.className = "qcard";

      var num = document.createElement("span");
      num.className = "qnum";
      num.textContent = i + 1;
      card.appendChild(num);

      var qbody = document.createElement("div");
      qbody.className = "qbody";
      nodes.forEach(function (n) { qbody.appendChild(n); });
      upgradeAnswers(qbody);
      card.appendChild(qbody);

      frag.appendChild(card);
    });
    return { fragment: frag, count: chunks.length };
  }

  function emptyState(big, strong, msg) {
    var div = document.createElement("div");
    div.className = "empty";
    var b = document.createElement("div"); b.className = "big"; b.textContent = big;
    var s = document.createElement("strong"); s.textContent = strong;
    div.appendChild(b);
    div.appendChild(s);
    div.appendChild(document.createTextNode(msg));
    return div;
  }

  // markdown text -> { id, title, body } (first H1 becomes the panel title).
  function toTopic(fileName, mdText, mode) {
    var tmp = document.createElement("div");
    tmp.innerHTML = window.marked.parse(mdText);
    var h1 = tmp.querySelector("h1");
    var title = h1 ? h1.textContent.trim() : fileName.replace(/\.md$/, "");
    if (h1) h1.parentNode.removeChild(h1);
    upgradeCallouts(tmp);

    if (mode === "questions") {
      var cards = toQuestionCards(tmp);
      tmp.innerHTML = "";
      tmp.appendChild(cards.count
        ? cards.fragment
        : emptyState("📝", "Practice coming soon",
            "Exercises for this chapter haven’t been added yet."));
    }
    return { id: slugify(title), title: title, body: tmp };
  }

  function buildToc(topics) {
    var nav = document.createElement("nav");
    nav.className = "toc";
    topics.forEach(function (t) {
      var a = document.createElement("a");
      a.href = "#" + t.id;
      a.textContent = t.title;
      nav.appendChild(a);
    });
    return nav;
  }

  function buildControls(panels) {
    var wrap = document.createElement("div");
    wrap.className = "controls";
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "toggle-all";
    var expanded = false;
    function sync() { btn.textContent = expanded ? "Collapse all" : "Expand all"; }
    btn.addEventListener("click", function () {
      expanded = !expanded;
      panels.forEach(function (p) { p.open = expanded; });
      sync();
    });
    sync();
    wrap.appendChild(btn);
    return wrap;
  }

  function buildPanel(topic) {
    var details = document.createElement("details");
    details.className = "topic";
    details.id = topic.id;
    var summary = document.createElement("summary");
    summary.textContent = topic.title;
    details.appendChild(summary);
    var body = document.createElement("div");
    body.className = "topic-body";
    while (topic.body.firstChild) body.appendChild(topic.body.firstChild);
    details.appendChild(body);
    return details;
  }

  function openFromHash() {
    var id = decodeURIComponent((location.hash || "").replace(/^#/, ""));
    if (!id) return;
    var el = document.getElementById(id);
    if (el && el.tagName === "DETAILS") {
      el.open = true;
      el.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function showError(mount, err) {
    mount.innerHTML =
      '<div class="empty">' +
      '<div class="big">📭</div>' +
      "<strong>Couldn’t load this page</strong>" +
      "The lessons load from separate files, so open the site with a tiny local server " +
      "(not by double-clicking the file):<br><br>" +
      "<code>py -m http.server</code><br>then visit <code>http://localhost:8000</code>" +
      "</div>";
    if (window.console) console.error("[coding]", err);
  }

  function init() {
    var mount = document.getElementById("app");
    if (!mount) return;
    if (!window.marked) { showError(mount, new Error("marked failed to load")); return; }

    var dir = mount.dataset.contentDir || DEFAULT_DIR;
    var mode = mount.dataset.mode || "notes";

    fetch(dir + "manifest.json", { cache: "no-cache" })
      .then(function (r) { if (!r.ok) throw new Error("manifest.json " + r.status); return r.json(); })
      .then(function (files) {
        return Promise.all(files.map(function (name) {
          return fetch(dir + name, { cache: "no-cache" })
            .then(function (r) { if (!r.ok) throw new Error(name + " " + r.status); return r.text(); })
            .then(function (text) { return toTopic(name, text, mode); })
            // One missing/broken file shouldn't blank the whole page — show a
            // friendly placeholder panel for it and keep the other chapters.
            .catch(function (err) {
              if (window.console) console.warn("[coding] skipped", name, err);
              var tmp = document.createElement("div");
              tmp.appendChild(emptyState("🚧", "Coming soon",
                "This chapter hasn’t been added yet — check back later!"));
              var title = name.replace(/\.md$/, "").replace(/^\d+[.\-]?\s*/, "").replace(/[-_]+/g, " ").trim();
              return { id: slugify(title || name), title: title || name, body: tmp };
            });
        }));
      })
      .then(function (topics) {
        var panels = topics.map(buildPanel);
        mount.innerHTML = "";
        mount.appendChild(buildToc(topics));
        mount.appendChild(buildControls(panels));
        panels.forEach(function (p) { mount.appendChild(p); });

        enhanceCodeBlocks(mount); // wire up Run buttons + syntax colours

        mount.addEventListener("click", function (e) {
          var a = e.target.closest && e.target.closest('a[href^="#"]');
          if (!a) return;
          var el = document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1)));
          if (el && el.tagName === "DETAILS") el.open = true;
        });
        window.addEventListener("hashchange", openFromHash);
        openFromHash();
      })
      .catch(function (err) { showError(mount, err); });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
