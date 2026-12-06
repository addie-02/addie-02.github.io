# Lecture notes: implementation & style guide

This guide is for whoever (human or AI agent) turns a lesson plan and its content into
pages on the **Teaching** tab of this Jekyll site. Follow it exactly: several rules exist
because the obvious alternative silently breaks the maths on the page.

The two existing lessons are reference implementations — read them first:

- `_lessons/01-derivatives.md` – every component in use (figure, all box types, dropdowns)
- `_lessons/02-higher-order-derivatives.md` – a shorter lesson

The course plan (chapter list, every lesson's slug and outline, and detailed plans ready
to implement) lives in `_lesson_plans/` – start from `_lesson_plans/00-course-plan.md`.
Jekyll ignores folders starting with `_` unless they are collections, so these files are
never published.

---

## 1. Workflow checklist

1. Create `_lessons/NN-slug.md` from the [template](#10-lesson-template) (section 10).
2. Fill in the front matter (section 3) and write the body using the components in
   section 5 and the maths rules in section 6.
3. Put any figures in `images/lessons/` (section 7).
4. Run the checker and fix every `ERROR`:

   ```bash
   python .github/scripts/check_lessons.py
   ```

5. Preview: `bundle exec jekyll serve -l -H localhost`, then open
   `http://localhost:4000/teaching/` and the lesson's own page. Check the items in
   section 9, then run `python .github/scripts/check_lessons.py --site` too.
6. Commit the lesson file and its images together.

Do **not** edit `_pages/teaching.md`, `_sass/_lessons.scss` or the layouts to add a lesson –
the Teaching page lists lessons automatically from their front matter.

---

## 2. Files and naming

| Thing | Location / pattern | Example |
| --- | --- | --- |
| Lesson file | `_lessons/NN-kebab-slug.md`, `NN` = global lesson number, 2 digits | `_lessons/03-taylor-series.md` |
| Lesson URL | `/lessons/kebab-slug/` (no number) | `/lessons/taylor-series/` |
| Figures | `images/lessons/NN-slug-figK.svg` (`.png` only for photos) | `images/lessons/03-taylor-series-fig1.svg` |

`NN` counts lessons across the whole course (lesson 1, 2, 3, … regardless of chapter) and is
the first number in every box title in that lesson (section 4).

---

## 3. Front matter

```yaml
---
title: "Taylor Series"                       # page title, Title Case
collection: lessons
permalink: /lessons/taylor-series/           # /lessons/<slug>/ – lowercase, hyphens, trailing slash
chapter: "01. Foundations of Calculus"       # "<two-digit chapter number>. <Chapter Name>"
chapter_order: 1                             # same number as in `chapter`
lesson_order: 3                              # position within the chapter: 1, 2, 3, ...
excerpt: "Approximating functions by polynomials, remainder terms, and common series."
---
```

- `chapter` must be **character-for-character identical** in every lesson of that chapter –
  lessons are grouped by this exact string. A typo creates a second chapter. Copy it from
  the table below.
- The chapter number is always **two digits** (`01.` … `11.`), so chapter names also sort
  correctly anywhere they are sorted as text. `chapter_order` is the same number without
  the leading zero (`chapter: "05. Partial Differential Equations"`, `chapter_order: 5`).
- `chapter_order` sets the order of chapters on the Teaching page; `lesson_order` sets the
  order inside a chapter. Both are whole numbers.
- `excerpt` is one sentence (≤ ~120 characters) listing what the lesson covers; it is shown
  next to the link on the Teaching page. No maths in the excerpt.
- Don't add `layout`, `author_profile` etc. – defaults in `_config.yml` handle them.

### Chapter strings

| `chapter_order` | `chapter` |
| --- | --- |
| 1 | `"01. Foundations of Calculus"` |
| 2 | `"02. Multivariable Calculus"` |
| 3 | `"03. First-Order ODEs"` |
| 4 | `"04. Linear Equations and Linear Systems"` |
| 5 | `"05. Partial Differential Equations"` |
| 6 | `"06. Nonlinear Dynamics"` |
| 7 | `"07. Population Ecology"` |
| 8 | `"08. Epidemiology"` |
| 9 | `"09. Pharmacology and Drug Resistance"` |
| 10 | `"10. Stochastic, Spatial and Agent-Based Models"` |
| 11 | `"11. Fractional-Order Models"` |

---

## 4. Lesson structure and house style

### Sections

Use numbered `##` headings. The usual shape (drop or rename sections that don't fit):

```markdown
## 1. Motivation              why this matters, ideally a mathematical-biology quantity
## 2. Definition              the formal definition box(es)
## 3. Interpretation          geometric / physical meaning, often with a figure
## 4. <Main results>          theorem boxes, each followed by a one-line intuition
## 5. <More results>
## 6. Worked examples         example boxes with "Show ..." dropdowns
```

Use `###` for subsections if needed. Never use `#` (the page title is already the H1).

### Numbering

- Every Definition, Theorem, Lemma, Proposition, Corollary, Example and Exercise is
  numbered **`N.k`**: `N` = lesson number (file prefix without leading zero), `k` = **one
  counter shared by all of them**, in order of appearance: Definition 3.1, Theorem 3.2,
  Example 3.3, Theorem 3.4, …
- Remarks and dropdowns are **not** numbered (`Remark`, or `Remark: <short title>`).
- Refer to boxes in text by name: "by Theorem 3.2", "the product rule (Theorem 1.3)".
  Cross-lesson references use the other lesson's numbers, e.g. "Theorem 1.7".
- Equations: number only those you refer back to (section 6.3). MathJax numbers them
  (1), (2), … per page automatically.

### Writing style

- **British spelling**: behaviour, centre, generalise, modelling, visualise.
- Audience: students meeting the topic for the first time. Lead with intuition, then the
  formal statement, then a one- or two-sentence plain-English explanation after it.
- Motivate with mathematical biology where natural: population density, drug
  concentration, resistant fraction, epidemic size, diffusion of a chemical.
- Use `**bold**` for a term at the moment it is defined; `*italics*` for emphasis.
- Em dashes `—` with spaces around them for asides — as in the existing lessons.
- Keep paragraphs short (2–4 sentences). Prefer a box or dropdown over a long paragraph.
- End the lesson by pointing forward when there is a next lesson
  ("…underpin Taylor expansions (Lesson 3)").

---

## 5. Components (copy-paste these)

All boxes follow the same pattern. **Rules for every component:**

- The opening tag must have `markdown="1"` (otherwise Markdown and maths inside are not
  processed correctly).
- **Do not indent** anything inside a box. Start every line at column 0. (Four spaces of
  indentation turns text into a code block.)
- The title `<span class="box-title">…</span>` is the first line inside the box.
- Leave a blank line before `</div>` / `</details>` whenever the last thing in the box is a
  display equation (section 6.2).

### 5.1 Definition (green bar)

```markdown
<div class="definition-box" markdown="1">
<span class="box-title">Definition 3.1 (Taylor Polynomial)</span>
Let $$f$$ be $$n$$ times differentiable at $$a$$. The **Taylor polynomial of degree $$n$$** is

$$
\begin{equation}
T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k.
\label{eq:taylor-poly}
\end{equation}
$$

</div>
```

### 5.2 Theorem, Lemma, Proposition, Corollary (blue bar)

All use `theorem-box`; change only the word in the title. Follow the statement with one or
two sentences of intuition inside the box.

```markdown
<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 3.2 (Taylor's Theorem)</span>

$$
f(x) = T_n(x) + R_n(x), \qquad R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}
$$

for some $$\xi$$ between $$a$$ and $$x$$. The remainder shrinks like $$(x-a)^{n+1}$$, so
near $$a$$ the polynomial is an excellent approximation.
</div>
```

A proof goes in a dropdown inside the theorem box (section 5.5) titled `Proof` – or
`Sketch proof` when it gives the idea rather than full rigour, which is the house default.
Where a full proof needs analysis beyond the course, say so in one line inside the dropdown.

### 5.3 Example and Exercise (orange bar)

State the problem and the answer in the box; put the working in a dropdown.
Exercises use the same box with `Exercise N.k` and a `Show solution` dropdown.

```markdown
<div class="example-box" markdown="1">
<span class="box-title">Example 3.3</span>
Find the degree-2 Taylor polynomial of $$e^x$$ at $$a = 0$$. By \eqref{eq:taylor-poly},

$$
T_2(x) = 1 + x + \tfrac{1}{2}x^2.
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Every derivative of $$e^x$$ is $$e^x$$, so $$f^{(k)}(0) = 1$$ for all $$k$$. Substituting
$$k = 0, 1, 2$$ into \eqref{eq:taylor-poly} gives the result.
</details>
</div>
```

### 5.4 Remark (grey bar)

For caveats, notation notes, connections and common mistakes. Not numbered.

```markdown
<div class="remark-box" markdown="1">
<span class="box-title">Remark: when the series fails</span>
A function can have derivatives of every order at $$a$$ and still not equal its Taylor
series anywhere except at $$a$$ itself.
</div>
```

### 5.5 Dropdown (collapsible)

Use for derivations, proofs, numeric checks, solutions and "check against …" asides.
Can sit inside any box or on its own. The `<summary>` text is an action:
"Show derivation", "Show step-by-step", "Show solution", "Proof", "Quick numeric check".

```markdown
<details class="dropdown-box" markdown="1">
<summary>Quick numeric check</summary>
For $$f(x) = x^2$$ at $$x = 2$$: $$h = 0.1, 0.01, 0.001$$ give $$4.1, 4.01, 4.001$$.
</details>
```

### 5.6 Figure with explanation side by side

Image on the left (60% width), explanation on the right; stacks on phones.
**This block is raw HTML** (no `markdown="1"`, because that would break the layout), so
inside it you must write paragraphs as `<p>…</p>` and inline maths as `\( … \)`
(not `$$`). It is the **only** place `\( \)` is used.

```html
<div class="figure-with-text">
  <img src="{{ site.baseurl }}/images/lessons/03-taylor-series-fig1.svg" alt="Graph of e^x with its degree 1, 2 and 3 Taylor polynomials at 0, which hug the curve more closely as the degree increases">
  <div class="figure-explanation">
    <p>
      The <span style="color:#648fff;">blue</span> curve is \(e^x\); the
      <span style="color:#fe6100;">orange</span> line is \(T_1\) …
    </p>
  </div>
</div>
```

### 5.7 Standalone figure (full width)

```markdown
![Short description of what the figure shows]({{ site.baseurl }}/images/lessons/03-taylor-series-fig2.svg)
```

### 5.8 Tables

Normal Markdown tables work, including maths in cells (use `$$…$$`):

```markdown
| $$n$$ | $$\dfrac{d^n}{dx^n}\sin x$$ |
| --- | --- |
| 0 | $$\sin x$$ |
| 1 | $$\cos x$$ |
```

### 5.9 Python code

Code shows how a result is computed or checked numerically (solving an ODE, plotting a
phase portrait, running a Gillespie simulation). It supports the maths; it never replaces
a derivation.

Put code in a dropdown whose summary starts with `Python:`, so readers who don't code can
skip it. Use a fenced block with the language named:

````markdown
<details class="dropdown-box" markdown="1">
<summary>Python: solve the logistic equation numerically</summary>

```python
import numpy as np
from scipy.integrate import solve_ivp

r, K = 1.0, 100.0

def logistic(t, N):
    return r * N * (1 - N / K)

sol = solve_ivp(logistic, (0, 10), [5.0], dense_output=True)
print(sol.y[0, -1])  # close to K = 100
```

The final value is close to $$K$$, as Theorem 12.4 predicts.
</details>
````

Rules:

- The fences (```` ```python ```` and ```` ``` ````) start at **column 0**, with a blank
  line before and after the block. Indentation *inside* the fence is fine – it is the only
  place indentation is allowed.
- Standard scientific stack only: `numpy`, `scipy`, `matplotlib`. Each block runs on its
  own (repeat imports rather than relying on an earlier block).
- Short: aim for under 25 lines. Name variables after the maths (`r`, `K`, `N0`, `beta`,
  `gamma`) and use the parameter values from the lesson's own example.
- Say in one sentence after the block what the output shows and which result it checks.
- Python's `{{` or `{%` (e.g. in some f-strings or dict literals) is read by Liquid and
  breaks the page. Avoid them, or wrap the whole block in `{% raw %}` … `{% endraw %}`.
- Plot code in a lesson uses the palette in section 7 and must not write files.

---

## 6. Maths rules (important)

The site renders maths with **MathJax 3**, but the Markdown processor (kramdown) runs first.
These rules keep kramdown from mangling the LaTeX. They were tested on this site; the
checker enforces them.

### 6.1 Inline maths: always `$$ … $$` inside a sentence

```markdown
Let $$f(x) = x^2$$ and note that $$f''(x) = 2$$.
```

Never use single dollars `$…$`. Kramdown doesn't recognise them as maths, so it:

| You write | What reaches the page | Result |
| --- | --- | --- |
| `$f''(x)$` | `f’‘(x)` (curly quotes) | renders as **f′‘(x)** |
| `$a*b*c$` | `a<em>b</em>c` | maths broken by italics |
| `$\{x : x>0\}$` | `{x : x>0}` | braces disappear |
| `$\|x\|$` at the start of a line | a table | whole paragraph wrecked |

`$$…$$` written **within a line of text** is inline maths; `$$` on its own line is display
maths (below). Both are safe.

### 6.2 Display maths: `$$` on its own lines, blank lines around

```markdown
The derivative is

$$
f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}.
$$

which is the slope of the tangent.
```

- A **blank line before** the opening `$$` and **after** the closing `$$` – always.
  Without the blank line after, a display equation that ends a box renders as inline maths.
- End display equations with punctuation (`.` or `,`) when they end a sentence or clause.
- Multi-line derivations: `\begin{aligned} … \end{aligned}` with `&=` alignment and `\\`
  line breaks, inside one `$$` block.

### 6.3 Numbered equations and references

Number an equation only if you refer to it later:

```markdown
$$
\begin{equation}
f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}
\label{eq:derivative-def}
\end{equation}
$$

The quotient in \eqref{eq:derivative-def} is the slope of the secant line.
```

- Labels: `eq:` + kebab-case description (`eq:product-rule`, `eq:taylor-poly`), unique
  within the lesson. Every `\eqref{…}` must match a `\label{…}` **in the same lesson**
  (labels don't work across pages – refer to other lessons by theorem number instead).
- Unnumbered display equations: no `equation` environment, just the maths.

### 6.4 LaTeX dos and don'ts

| Instead of | Write | Why |
| --- | --- | --- |
| `\|x\|` (absolute value), double bars (norm) | `\lvert x \rvert`, `\lVert v \rVert` | a pipe character can create a table (and these space correctly) |
| `a \| b` ("divides", "given") | `a \mid b` | same |
| `\frac` inside inline text that looks cramped | `\tfrac{1}{2}` inline, `\dfrac` for emphasis | readable line height |
| `\text{...}` for words in maths | fine – e.g. `\text{for } x > 0` | |
| `\mathbb{R}`, `\binom{n}{k}`, `\bmod`, `\partial` | all fine | AMS packages are loaded |
| Custom macros (`\newcommand`) | write the expanded LaTeX | macros aren't shared between pages |

### 6.5 Notation conventions (match existing lessons)

- Derivatives: $$f'(x)$$, $$f''(x)$$, $$f^{(n)}(x)$$; Leibniz $$\dfrac{dy}{dx}$$ with an
  italic `d` (plain `d`, not `\mathrm{d}`). Time derivatives $$\dot{f}$$, $$\ddot{f}$$.
- Increments $$\Delta x$$; limits $$h \to 0$$; real line $$\mathbb{R}$$.
- Functions of time in biology contexts: $$N(t)$$ population, $$C(t)$$ concentration,
  $$K$$ carrying capacity, $$r$$ growth rate.

---

## 7. Figures

- Make figures with **Matplotlib**, save as **SVG** (`plt.savefig(path, format="svg",
  bbox_inches="tight")`), white background (the default). PNG only for photos.
- Use this **colour-blind-safe palette** (already used in Lesson 1); refer to curves by
  colour name in the explanation text using matching `<span style="color:…">`:

  | Name | Hex |
  | --- | --- |
  | blue | `#648fff` |
  | purple | `#785ef0` |
  | pink | `#dc267f` |
  | orange | `#fe6100` |
  | yellow | `#ffb000` |
  | green | `#24a148` |
  | black (axes, main curve) | `#222831` |

- Readable at ~500 px wide: font size ≥ 12 pt, line width ≥ 1.5, few gridlines, axis
  labels in LaTeX (`r"$x$"`), no figure title (the text explains it).
- Every image needs **alt text** that describes what the figure shows, not "figure 1".
- Keep the generating script out of the site, or commit it next to the lesson plan
  elsewhere; only the SVG goes in `images/lessons/`.

---

## 8. Linking

- To another lesson: `[Lesson 2]({{ "/lessons/higher-order-derivatives/" | relative_url }})`
- To a section in the same lesson: headings get automatic IDs, e.g.
  `## 3. Geometric interpretation` → `[see above](#3-geometric-interpretation)`.
- External links: normal Markdown links; prefer stable sources (textbooks, DOIs).

---

## 9. Checking your work

1. `python .github/scripts/check_lessons.py` – must print `OK`. It checks front matter,
   numbering, `markdown="1"`, indentation, `$`/`$$` use, `|` in maths, blank lines around
   display maths, labels/refs, image paths and alt text.
2. Build or serve the site, then `python .github/scripts/check_lessons.py --site` – checks
   the generated HTML for curly quotes in maths, stray `$`, accidental tables and code
   blocks.
3. Look at the page in a browser (light **and** dark mode via the moon icon):
   - the lesson appears under the right chapter, in the right position, on `/teaching/`;
   - no raw LaTeX or red MathJax errors anywhere; numbered equations show (1), (2), …;
   - every dropdown opens and its contents render (open them all);
   - figures load and the explanation colours match the curves;
   - the page is readable at phone width.

---

## 10. Lesson template

Copy to `_lessons/NN-slug.md` and replace everything in `<…>`.

```markdown
---
title: "<Lesson Title>"
collection: lessons
permalink: /lessons/<slug>/
chapter: "<CC>. <Chapter Name>"
chapter_order: <C>
lesson_order: <position in chapter>
excerpt: "<One sentence: what this lesson covers.>"
---

## 1. Motivation

<Why this matters; a mathematical-biology quantity if natural. Inline maths like $$N(t)$$.>

## 2. Definition

<One sentence of intuition before the formal statement.>

<div class="definition-box" markdown="1">
<span class="box-title">Definition <N>.1 (<Name>)</span>
<Statement.>

$$
\begin{equation}
<formula>
\label{eq:<name>}
\end{equation}
$$

</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark</span>
<Notation, caveat or connection.>
</div>

## 3. <Main results>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem <N>.2 (<Name>)</span>

$$
<formula>
$$

<One or two sentences of intuition.>

<details class="dropdown-box" markdown="1">
<summary>Proof</summary>
<Proof.>
</details>
</div>

## 4. Worked examples

<div class="example-box" markdown="1">
<span class="box-title">Example <N>.3</span>
<Problem and answer, citing \eqref{eq:<name>}.>

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
<Working.>
</details>
</div>
```

---

## 11. What the lesson plan should provide

When a lesson is drafted elsewhere (e.g. by another agent) for implementation here, the
draft should include, per lesson:

- lesson number `N`, chapter number and name, position in chapter, title, URL slug,
  one-sentence excerpt;
- the section outline (section 4);
- every definition / theorem / example / exercise / remark, marked with its type, so it
  can be placed in the right box and numbered;
- which equations are referred to later (these get `\label`s);
- what goes in dropdowns (derivations, sketch proofs, solutions, Python);
- each figure: what it shows, the curves/colours, and alt text – or the Matplotlib code;
- maths written in LaTeX. Any delimiters are fine in the draft; they are converted to
  this guide's rules on implementation.
