#!/usr/bin/env python3
"""Check lecture-note files in _lessons/ against LESSONS_GUIDE.md.

Usage (from the repository root):
    python .github/scripts/check_lessons.py              # every lesson
    python .github/scripts/check_lessons.py _lessons/03-taylor-series.md

Add --site to also check the built HTML in _site/ (run `bundle exec jekyll build`
or have `jekyll serve` running first).

Exit code 0 = no errors (warnings may still be printed), 1 = errors found.
Standard library only.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LESSONS = ROOT / "_lessons"

REQUIRED_FIELDS = ["title", "collection", "permalink", "chapter", "chapter_order",
                   "lesson_order", "excerpt"]
BOX_CLASSES = ["definition-box", "theorem-box", "example-box", "remark-box"]
TITLE_RE = re.compile(r'<span class="box-title">(Definition|Theorem|Lemma|Corollary|Proposition|'
                      r'Example|Exercise)\s+(\d+)\.(\d+)\b')
SINGLE_DOLLAR = re.compile(r'(?<![$\\])\$(?!\$)[^$\n]+?(?<![$\\])\$(?!\$)')
INLINE_DOUBLE = re.compile(r'\$\$(.+?)\$\$')


class Report:
    def __init__(self, path):
        self.path, self.errors, self.warnings = path, [], []

    def err(self, line, msg):
        self.errors.append((line, msg))

    def warn(self, line, msg):
        self.warnings.append((line, msg))

    def print(self):
        rel = self.path.relative_to(ROOT)
        for kind, items in (("ERROR", self.errors), ("warn ", self.warnings)):
            for line, msg in sorted(items):
                where = f"{rel}:{line}" if line else str(rel)
                print(f"  {kind} {where}  {msg}")


def parse_front_matter(text):
    if not text.startswith("---"):
        return None, 0
    end = text.index("\n---", 3)
    fm = {}
    for raw in text[3:end].strip().splitlines():
        if ":" in raw:
            key, value = raw.split(":", 1)
            fm[key.strip()] = value.strip().strip('"').strip("'")
    return fm, text[: end + 4].count("\n")


def check_source(path, all_permalinks, all_orders):
    rep = Report(path)
    text = path.read_text(encoding="utf-8")
    fm, body_start = parse_front_matter(text)

    # ---- front matter -------------------------------------------------------
    if fm is None:
        rep.err(1, "missing front matter (--- block at top of file)")
        return rep
    for field in REQUIRED_FIELDS:
        if field not in fm or fm[field] == "":
            rep.err(1, f"front matter: missing '{field}'")
    if fm.get("collection", "lessons") != "lessons":
        rep.err(1, "front matter: collection must be 'lessons'")
    permalink = fm.get("permalink", "")
    if permalink and not re.fullmatch(r"/lessons/[a-z0-9-]+/", permalink):
        rep.err(1, "front matter: permalink must look like /lessons/kebab-case-slug/")
    all_permalinks.setdefault(permalink, []).append(path.name)
    for field in ("chapter_order", "lesson_order"):
        if field in fm and not fm[field].isdigit():
            rep.err(1, f"front matter: {field} must be a whole number")
    chapter = fm.get("chapter", "")
    m = re.match(r"(\d{2})\. ", chapter)
    if chapter and not m:
        rep.err(1, 'front matter: chapter must start with its two-digit number, '
                   'e.g. "02. Multivariable Calculus"')
    elif m and fm.get("chapter_order", "").isdigit() and int(m.group(1)) != int(fm["chapter_order"]):
        rep.err(1, "front matter: chapter number and chapter_order disagree")
    all_orders.setdefault((chapter, fm.get("lesson_order")), []).append(path.name)
    file_num = re.match(r"(\d+)-", path.name)
    if not file_num:
        rep.err(0, "file name must start with the lesson number, e.g. 03-taylor-series.md")

    # ---- body ---------------------------------------------------------------
    lines = text.splitlines()
    in_display = False
    display_start = 0
    in_fence = False            # inside a ``` fenced code block
    fence_start = 0
    raw_html_depth = 0          # inside an element without markdown="1"
    labels = {}
    numbers = {}
    for idx in range(body_start, len(lines)):
        n = idx + 1
        line = lines[idx]
        stripped = line.strip()

        # Fenced code blocks (Python etc.): skip all maths/indent checks inside
        if stripped.startswith("```"):
            if not in_fence:
                if line != stripped:
                    rep.err(n, "code fence must start at column 0")
                if stripped == "```":
                    rep.warn(n, "name the language on the opening fence, e.g. ```python")
                fence_start = n
            in_fence = not in_fence
            continue
        if in_fence:
            if "{{" in line or "{%" in line:
                rep.err(n, "'{{' or '{%' in code is read by Liquid: wrap the block in "
                           "{% raw %} ... {% endraw %}")
            continue

        if stripped == "$$":
            in_display = not in_display
            if in_display:
                display_start = n
                prev = lines[idx - 1].strip() if idx > 0 else ""
                if prev and not prev.startswith("<summary") and not prev.startswith("<span class=\"box-title\""):
                    rep.err(n, "display math: leave a blank line before the opening $$")
            else:
                nxt = lines[idx + 1].strip() if idx + 1 < len(lines) else ""
                if nxt.startswith("</div>") or nxt.startswith("</details>"):
                    rep.err(n, "display math: add a blank line between closing $$ and "
                               f"{nxt} (otherwise it renders inline)")
                elif nxt:
                    rep.err(n, "display math: leave a blank line after the closing $$")
            continue

        if in_display:
            for lab in re.findall(r"\\label\{([^}]+)\}", line):
                if lab in labels:
                    rep.err(n, f"duplicate \\label{{{lab}}} (first on line {labels[lab]})")
                labels[lab] = n
                if not lab.startswith("eq:"):
                    rep.warn(n, f"label '{lab}' should start with 'eq:'")
            if "|" in line:
                pass  # pipes are fine inside display blocks
            continue

        # Opening/closing tags for boxes and dropdowns
        for cls in BOX_CLASSES:
            if f'class="{cls}"' in line and 'markdown="1"' not in line:
                rep.err(n, f'<div class="{cls}"> needs markdown="1"')
        if "<details" in line and 'markdown="1"' not in line:
            rep.err(n, '<details> needs markdown="1"')
        if '<div class="figure-with-text">' in line:
            raw_html_depth = 1
        elif raw_html_depth:
            raw_html_depth += line.count("<div") - line.count("</div>")
            if raw_html_depth <= 0:
                raw_html_depth = 0

        if raw_html_depth:
            if INLINE_DOUBLE.search(line) or SINGLE_DOLLAR.search(line):
                rep.err(n, r"inside figure-with-text use \( ... \) for maths, not $ or $$")
            continue

        if re.match(r"^( {4,}|\t)\S", line) and not stripped.startswith("<"):
            rep.err(n, "line indented 4+ spaces: Markdown turns it into a code block")
        elif re.match(r"^ {1,3}\S", line) and not stripped.startswith("<"):
            rep.warn(n, "don't indent text inside boxes; start lines at column 0")

        if SINGLE_DOLLAR.search(line):
            rep.err(n, "inline maths must use $$...$$, not $...$")
        if re.search(r"\\\(|\\\[", line):
            rep.err(n, r"use $$...$$ in Markdown text; \( \) is only for figure-with-text")
        for span in INLINE_DOUBLE.findall(line):
            if "|" in span:
                rep.err(n, r"'|' in inline maths can turn the paragraph into a table: "
                           r"use \lvert x \rvert, \lVert v \rVert or \mid")

        for kind, a, b in TITLE_RE.findall(line):
            if file_num and a != str(int(file_num.group(1))):
                rep.err(n, f"{kind} {a}.{b}: first number should be the lesson number "
                           f"{int(file_num.group(1))}")
            key = f"{a}.{b}"
            if key in numbers:
                rep.err(n, f"number {key} already used on line {numbers[key]} "
                           "(one counter is shared by all boxes)")
            numbers[key] = n

    if in_display:
        rep.err(display_start, "display math opened with $$ but never closed")
    if in_fence:
        rep.err(fence_start, "code fence opened with ``` but never closed")

    for ref in re.findall(r"\\eqref\{([^}]+)\}", text):
        if ref not in labels:
            rep.err(0, f"\\eqref{{{ref}}} has no matching \\label in this lesson")

    seq = [int(b) for _, b in sorted((v, k.split(".")[1]) for k, v in numbers.items())]
    if seq and seq != list(range(1, len(seq) + 1)):
        rep.warn(0, f"box numbers are not 1, 2, 3, ... in order: {seq}")

    for img in re.findall(r'(?:src="\{\{ site\.baseurl \}\}|\]\(\{\{ site\.baseurl \}\})(/images/[^")]+)', text):
        if not (ROOT / img.lstrip("/")).exists():
            rep.err(0, f"image not found: {img}")
    for tag in re.findall(r"<img [^>]*>", text):
        if 'alt="' not in tag or 'alt=""' in tag:
            rep.err(0, "every <img> needs descriptive alt text")

    return rep


def check_site(path):
    """Look at the built page for symptoms of the problems above."""
    rep = Report(path)
    fm, _ = parse_front_matter(path.read_text(encoding="utf-8"))
    built = ROOT / "_site" / fm.get("permalink", "").strip("/") / "index.html"
    if not built.exists():
        rep.warn(0, f"--site: {built.relative_to(ROOT)} not found (build the site first)")
        return rep
    html = built.read_text(encoding="utf-8")
    body = html[html.find("page__content"):]
    body = body[: body.find("</section>")]
    has_fence = "```" in path.read_text(encoding="utf-8")
    body = re.sub(r"<pre.*?</pre>", "", body, flags=re.S)  # code blocks may contain $ or |
    maths = re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", body, flags=re.S)
    if any(re.search("[\u2018\u2019\u201c\u201d]", a + b) for a, b in maths):
        rep.err(0, "--site: curly quotes inside maths (an apostrophe was converted)")
    outside = re.sub(r"\\\(.*?\\\)|\\\[.*?\\\]", "", body, flags=re.S)
    outside = re.sub(r'<div class="figure-with-text">.*?</div>\s*</div>', "", outside, flags=re.S)
    if "$" in outside:
        rep.err(0, "--site: a stray $ reached the page (maths not recognised)")
    if "<table" in body and "|" not in path.read_text(encoding="utf-8").split("---", 2)[2].replace("$$", ""):
        rep.err(0, "--site: an accidental table was created")
    if "<pre" in html[html.find("page__content"):] and not has_fence:
        rep.warn(0, "--site: page contains a code block; check nothing was indented by mistake")
    return rep


def main():
    args = [a for a in sys.argv[1:] if a != "--site"]
    files = [Path(a).resolve() for a in args] or sorted(LESSONS.glob("*.md"))
    permalinks, orders = {}, {}
    reports = [check_source(f, permalinks, orders) for f in files]
    if "--site" in sys.argv:
        reports += [check_site(f) for f in files]

    failed = False
    for rep in reports:
        if rep.errors or rep.warnings:
            rep.print()
        failed |= bool(rep.errors)
    for link, names in permalinks.items():
        if link and len(names) > 1:
            print(f"  ERROR permalink {link} used by {', '.join(names)}")
            failed = True
    for (chapter, order), names in orders.items():
        if len(names) > 1:
            print(f"  ERROR lesson_order {order} used twice in '{chapter}': {', '.join(names)}")
            failed = True

    print(f"Checked {len(files)} lesson(s): {'errors found' if failed else 'OK'}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
