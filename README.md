# Learn to Code — Python 🐍

A beginner Python course for Shambhvi. The **lessons live in plain Markdown
files**, one per chapter; the page fetches them and renders collapsible sections
in the browser. Every Python example has a **▶ Run button** that runs the code
right in the browser, and every chapter also ships as a **real `.py` file** you
can open and run on your own computer. No build step — published with **GitHub Pages**.

## The three pages

| Page | What it is |
|---|---|
| `index.html` — **📘 Lessons** | The chapters. Read, then press **▶ Run** on any code box. |
| `practice.html` — **📝 Practice** | Challenges per chapter, with tap-to-reveal answers. |
| `playground.html` — **🎮 Playground** | A free space to type any Python and run it. |

## Files

| Path | What it is |
|---|---|
| `content/python/*.md` | The lessons — one Markdown file per chapter. **Edit these.** |
| `content/python/manifest.json` | The ordered list of lesson files to show. |
| `content/python-practice/*.md` | The practice challenges — one file per chapter. |
| `content/python-practice/manifest.json` | The ordered list of practice files. |
| `code/python/*.py` | The real, fully-commented programs — open and run with `py`. |
| `assets/js/app.js` | Loads a manifest + `.md` files, renders the page, and turns every `python` block into a runnable one. |
| `assets/js/runner.js` | Runs Python in the browser using Pyodide (loaded on first ▶ Run). |
| `assets/js/playground.js` | Wires the Playground editor to the runner. |
| `assets/js/marked.min.js` | The Markdown parser (vendored — `marked` v12.0.2). |
| `assets/css/style.css` | All the styling, in one commented stylesheet. |
| `.nojekyll` | Tells GitHub Pages to serve the files as-is. |

## Editing a lesson

Just edit the Markdown in `content/python/`. The first `#` heading in a file is
the chapter title on the collapsible panel; use `##` for sub-topics, `-` for
bullets, `**bold**` for emphasis. A fenced code block tagged `python` becomes a
runnable box automatically:

````markdown
```python
print("Hello!")
```
````

You can give a code box a filename label with a `# file:` first line (it's hidden
from the shown code):

````markdown
```python
# file: my_demo.py
print("Hello!")
```
````

### Coloured callout boxes

Write them as GitHub-style alerts:

| You write | You get |
|---|---|
| `> [!TIP]` | 💡 green tip box |
| `> [!WARNING]` or `> [!CAUTION]` | ⚠️ red "watch out" box |
| `> [!NOTE]` | 📘 blue note box |
| `> [!IMPORTANT]` | 📝 purple example box |

### Adding a new chapter

1. Create `content/python/<chapter>.md` starting with a `# Title` line.
2. Add `"<chapter>.md"` to `content/python/manifest.json` (its order = page order).
3. (Optional) Add a matching `code/python/chNN_name.py` and a practice file.

## Practice page

`practice.html` shares the same engine. Each file in `content/python-practice/`
becomes **auto-numbered cards**, each with a tap-to-reveal **answer**. Separate
challenges with a blank-line-padded `---`, and put the solution in a `> [!ANSWER]`
block. **Don't number the challenges yourself** — the page does it.

## Running the real `.py` files on your computer

On this computer Python starts with **`py`** (not `python`). Open Command Prompt,
go to the folder, and run a file:

    cd Downloads\shambhvi_coding\code\python
    py ch01_getting_started.py

> Tip for the code files: the Windows console can't print emoji, so the `.py`
> files keep their printed output in plain text. Emoji live in the lessons.

## Local preview of the website

The lessons load from separate files, so you need a tiny local server —
**double-clicking `index.html` won't work**. From the repo root:

    py -m http.server

then open <http://localhost:8000>. (The in-page **▶ Run** button also needs the
internet the first time, to download Python into the browser.)

## Published site

Served by GitHub Pages from `main` / root once published, e.g.
`https://<username>.github.io/shambhvi_coding/`.
