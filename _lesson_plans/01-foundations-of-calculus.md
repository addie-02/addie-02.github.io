# Detailed plans: Chapter 01. Foundations of Calculus (Lessons 03–05)

Format follows `LESSONS_GUIDE.md` section 11. Maths below uses `$…$` for brevity; convert
to the guide's `$$…$$` rules when implementing. Box numbers are final (one counter per
lesson). "(label)" marks an equation that gets a `\label` because it is referred to later.

Front matter common to all three: `chapter: "01. Foundations of Calculus"`, `chapter_order: 1`.

---

## Lesson 03 — Taylor Series

- File `_lessons/03-taylor-series.md`, slug `taylor-series`, `lesson_order: 3`
- Excerpt: "Approximating functions by polynomials, the remainder term, and the standard series."
- Prerequisites: Lessons 01–02 (derivatives, $f^{(n)}$, Example 2.6).
- Used later by: 25 (finite differences), 26 and 28 (linearisation), 41 (low-concentration kinetics).

### 1. Motivation
Logistic growth $f(N) = rN(1 - N/K)$ is nonlinear, but when $N$ is tiny it behaves like
$rN$: exponential growth. Replacing a complicated function by a simple polynomial near a
point is the single most-used approximation in mathematical modelling (stability analysis,
numerical schemes, small-dose pharmacology). Ask: *how good is the approximation, and how
far from the point can we trust it?*

### 2. The best straight line
- **Definition 3.1 (Linear approximation).** $L(x) = f(a) + f'(a)(x - a)$ (label `eq:linearisation`).
  Intuition: the tangent line from Lesson 1, used as a stand-in for $f$ near $a$.
- **Example 3.2.** Estimate $\sqrt{4.1}$ using $a = 4$: $L(4.1) = 2 + \tfrac14(0.1) = 2.025$; true value $2.02485\ldots$
  Dropdown "Show step-by-step": $f'(x) = \tfrac{1}{2\sqrt{x}}$, $f'(4) = \tfrac14$. Second dropdown "Why is it an overestimate?": $f'' < 0$ (concave, Lesson 2), so the tangent lies above the curve.

### 3. Taylor polynomials
- One sentence of intuition: match more derivatives, get a better fit.
- **Definition 3.3 (Taylor polynomial).** For $f$ that is $n$ times differentiable at $a$,
  $T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k$ (label `eq:taylor-poly`).
- **Remark: Maclaurin.** $a = 0$ is called a Maclaurin polynomial; $0! = 1$ and $f^{(0)} = f$.
- **Theorem 3.4 (Derivatives match).** $T_n^{(k)}(a) = f^{(k)}(a)$ for $k = 0, \ldots, n$.
  Intuition: $T_n$ is the unique degree-$n$ polynomial agreeing with $f$ to $n$th order at $a$.
  Dropdown "Sketch proof": differentiating $(x-a)^j$ exactly $k$ times and setting $x = a$ gives $0$ unless $j = k$, when it gives $k!$ — which cancels the $k!$ in the denominator.
- **Example 3.5.** $T_3$ of $e^x$ at $0$ is $1 + x + \tfrac{x^2}{2} + \tfrac{x^3}{6}$. Dropdown: every derivative is $e^x$ (Example 2.6 with $k = 1$), so all coefficients are $1/k!$.
- **Figure 1** (`03-taylor-series-fig1.svg`, figure-with-text): $e^x$ on $[-2, 2]$ in black `#222831`; $T_1$ blue `#648fff`; $T_2$ orange `#fe6100`; $T_3$ pink `#dc267f`; y-limits $[-1, 7.5]$.
  Explanation names each colour and notes the fit is excellent near $0$ and degrades with $\lvert x \rvert$, more slowly as $n$ increases.
  Alt: "Graph of e to the x with its first, second and third degree Taylor polynomials about zero, which hug the curve over a wider interval as the degree increases".

### 4. How big is the error?
- **Theorem 3.6 (Taylor's theorem, Lagrange remainder).** If $f^{(n+1)}$ exists on an interval containing $a$ and $x$, then
  $f(x) = T_n(x) + R_n(x)$, $R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}$ for some $\xi$ between $a$ and $x$ (label `eq:lagrange-remainder`).
  Intuition: the error looks like the *next* term, with the derivative evaluated somewhere in between; it shrinks like $(x-a)^{n+1}$.
  Dropdown "Sketch proof": fix $x$; define $F(t) = f(x) - \sum_{k=0}^{n} \frac{f^{(k)}(t)}{k!}(x-t)^k - M(x-t)^{n+1}$ with $M$ chosen so $F(a) = 0$. Also $F(x) = 0$, so Rolle's theorem gives $\xi$ with $F'(\xi) = 0$. The sum telescopes when differentiated: $F'(t) = -\frac{f^{(n+1)}(t)}{n!}(x-t)^n + M(n+1)(x-t)^n$, so $M = f^{(n+1)}(\xi)/(n+1)!$. Note $n = 0$ is the mean value theorem.
- **Example 3.7.** Bound the error of $T_3$ for $e^{0.5}$: $\lvert R_3 \rvert \le e^{0.5}(0.5)^4/24 \approx 0.0043$; the actual error is $1.648721 - 1.645833 = 0.0029$.
  Dropdown "Show step-by-step": $f^{(4)}(\xi) = e^\xi \le e^{0.5}$ for $\xi \in [0, 0.5]$.
- **Python dropdown** "Python: error of $T_n$ against the bound": loop $n = 1..6$, print actual error and Lagrange bound for $e^{0.5}$ using `math.factorial`; sentence after: the bound always sits above the true error and both fall roughly by a factor $(n+2)/0.5$ per step.

### 5. Taylor series
- **Definition 3.8 (Taylor series).** $\sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(x-a)^k$; it *represents* $f$ where $R_n(x) \to 0$.
- **Theorem 3.9 (Standard Maclaurin series).** Table (Markdown table, maths in cells):
  $e^x$ (all $x$); $\sin x$, $\cos x$ (all $x$); $\frac{1}{1-x} = \sum x^k$ ($\lvert x \rvert < 1$); $\ln(1+x) = \sum_{k\ge1} \frac{(-1)^{k+1}x^k}{k}$ ($-1 < x \le 1$); $(1+x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2!}x^2 + \cdots$ ($\lvert x \rvert < 1$).
  Intuition: each comes from Definition 3.3 directly; the interval says where the remainder dies away.
  Dropdown "Sketch proof for $e^x$": $\lvert R_n \rvert \le e^{\lvert x \rvert}\lvert x \rvert^{n+1}/(n+1)! \to 0$ for every fixed $x$ because factorials beat powers.
- **Remark: radius of convergence.** A series may only converge near $a$; $\ln(1+x)$ fails beyond $x = 1$.
  **Python dropdown** "Python: partial sums of ln(1+x)": plot partial sums $n = 2, 5, 10, 20$ against $\ln(1+x)$ on $[-0.9, 1.5]$ (palette colours); sentence: partial sums converge for $x \le 1$ and fan out for $x > 1$.
- **Remark: smooth is not enough.** $f(x) = e^{-1/x^2}$ ($f(0) = 0$) has every derivative zero at $0$, so its Maclaurin series is $0$, which equals $f$ only at $x = 0$.

### 6. Taylor series in mathematical biology
- **Example 3.10 (Linearising logistic growth near carrying capacity).** With $n = N - K$, $f(K) = 0$ and $f'(K) = -r$, so $\frac{dn}{dt} \approx -rn$: small deviations from $K$ decay at rate $r$. Dropdown with the derivative $f'(N) = r(1 - 2N/K)$. Forward pointer: this is linear stability analysis, Lesson 26.
- **Example 3.11 (Saturating uptake at low concentration).** $\frac{VC}{K_m + C} = \frac{V}{K_m}C - \frac{V}{K_m^2}C^2 + O(C^3)$ for $C \ll K_m$, using the geometric series. Intuition: at low drug concentrations saturating elimination looks first-order (linear). Dropdown with the factorisation $\frac{V C}{K_m}\cdot\frac{1}{1 + C/K_m}$.
- **Example 3.12 (Finite differences).** Adding the Taylor expansions of $f(x \pm h)$ gives
  $f''(x) = \frac{f(x+h) - 2f(x) + f(x-h)}{h^2} + O(h^2)$ (label `eq:second-difference`); subtracting them gives the central difference $f'(x) \approx \frac{f(x+h)-f(x-h)}{2h}$. Dropdown "Show derivation" with both expansions to fourth order. Forward pointer: Lesson 25 builds PDE solvers from \eqref{eq:second-difference}.
- **Remark: big-O notation.** $O(h^2)$ means "bounded by a constant times $h^2$ as $h \to 0$".

### 7. Exercises
- **Exercise 3.13.** Maclaurin series of $\cos x$ to $x^4$; estimate $\cos(0.2)$. Solution: $1 - 0.02 + 0.0000667 = 0.9800667$ (true $0.9800666$).
- **Exercise 3.14.** $T_2$ of $\ln x$ about $a = 1$; estimate $\ln 1.1$. Solution: $(x-1) - \tfrac12(x-1)^2$, giving $0.095$ (true $0.09531$); error bound via Theorem 3.6 with $f'''(\xi) = 2/\xi^3 \le 2$: $\lvert R_2 \rvert \le 0.001/3$.
- **Exercise 3.15.** A drug decays as $C(t) = C_0 e^{-kt}$. Show the fraction eliminated by time $t$ is $\approx kt$ for small $t$ and find the relative error of this approximation at $kt = 0.1$. Solution: $1 - e^{-kt} = kt - \tfrac{(kt)^2}{2} + \cdots$; exact $0.09516$ vs $0.1$, relative error about $5\%$.

### Closing remark
Remark: "Taylor's theorem returns throughout the course: Lesson 7 extends it to functions of two variables, Lesson 25 turns \eqref{eq:second-difference} into numerical schemes, and Lessons 26 and 28 use the linear term to decide whether equilibria are stable."

### Figure script (keep outside the site)
```python
import numpy as np, matplotlib.pyplot as plt
x = np.linspace(-2, 2, 400)
fig, ax = plt.subplots(figsize=(5, 3.6))
ax.plot(x, np.exp(x), color="#222831", lw=2.2, label=r"$e^x$")
ax.plot(x, 1 + x, color="#648fff", lw=1.8, label=r"$T_1$")
ax.plot(x, 1 + x + x**2/2, color="#fe6100", lw=1.8, label=r"$T_2$")
ax.plot(x, 1 + x + x**2/2 + x**3/6, color="#dc267f", lw=1.8, label=r"$T_3$")
ax.set_ylim(-1, 7.5); ax.set_xlabel(r"$x$"); ax.legend(frameon=False, fontsize=12)
ax.spines[["top", "right"]].set_visible(False)
plt.savefig("images/lessons/03-taylor-series-fig1.svg", format="svg", bbox_inches="tight")
```

---

## Lesson 04 — Integration and the Fundamental Theorem

- File `_lessons/04-integration.md`, slug `integration`, `lesson_order: 4`
- Excerpt: "Riemann sums, definite and indefinite integrals, and the Fundamental Theorem of Calculus."
- Used later by: 05, 09, 12 (separable ODEs), 41 (AUC), 51 (fractional integrals).

### 1. Motivation
Rates are what models specify; totals are what we measure. A blood-concentration curve
$C(t)$ gives the total drug exposure — the **area under the curve (AUC)**, a standard
pharmacological measure — only after summing $C\,\Delta t$ over time. Integration is that
summing, made exact.

### 2. Area as a limit of sums
- **Definition 4.1 (Riemann sum and definite integral).** Partition $[a, b]$ into $n$ strips of width $\Delta x = (b-a)/n$ with sample points $x_i^*$; $\int_a^b f(x)\,dx = \lim_{n\to\infty}\sum_{i=1}^{n} f(x_i^*)\Delta x$ when the limit exists and does not depend on the sample points (label `eq:riemann`).
  Intuition: rectangles under the curve, infinitely thin.
- **Remark: signed area and integrability.** Area below the axis counts negatively. Every continuous function on $[a, b]$ is integrable (proved in analysis courses).
- **Figure 1** (`04-integration-fig1.svg`, figure-with-text): $C(t) = 10e^{-0.5t}$ on $[0, 8]$ in blue `#648fff`; right-endpoint rectangles, $n = 8$, outlined/filled orange `#fe6100` at alpha 0.35. Explanation: rectangles underestimate because $C$ is decreasing; as $n$ grows the shortfall vanishes. Alt: "Exponentially decaying drug concentration curve with eight rectangles beneath it approximating the area under the curve".
- **Example 4.2.** $\int_0^1 x^2\,dx = 1/3$ from right-endpoint sums. Dropdown: $\sum_{i=1}^{n}(i/n)^2(1/n) = \frac{(n+1)(2n+1)}{6n^2} \to \frac13$, using $\sum i^2 = n(n+1)(2n+1)/6$.

### 3. Properties
- **Theorem 4.3 (Properties of the definite integral).** Linearity; $\int_a^b + \int_b^c = \int_a^c$; $\int_b^a = -\int_a^b$; if $f \le g$ then $\int_a^b f \le \int_a^b g$. Intuition: all inherited from finite sums. (No proof dropdown — one line saying so.)
- **Definition 4.4 (Average value).** $\bar f = \frac{1}{b-a}\int_a^b f(x)\,dx$.
- **Theorem 4.5 (Mean value theorem for integrals).** For continuous $f$ there is $c \in [a, b]$ with $f(c) = \bar f$. Intuition: a continuous curve must pass through its own average. Dropdown "Sketch proof": $\min f \le \bar f \le \max f$ by Theorem 4.3, then the intermediate value theorem.

### 4. Antiderivatives
- **Definition 4.6 (Antiderivative and indefinite integral).** $F' = f$; $\int f(x)\,dx = F(x) + C$.
- **Remark: standard antiderivatives.** Table: $x^n$ ($n \ne -1$), $1/x \to \ln\lvert x \rvert$, $e^{kx}$, $\sin$, $\cos$, $1/(1+x^2) \to \arctan x$.

### 5. The Fundamental Theorem of Calculus
- **Theorem 4.7 (FTC, part 1).** If $f$ is continuous, $G(x) = \int_a^x f(u)\,du$ satisfies $G'(x) = f(x)$ (label `eq:ftc1`).
  Intuition: the rate at which accumulated area grows is the height of the curve at the moving edge.
  Dropdown "Sketch proof": $G(x+h) - G(x) = \int_x^{x+h} f$, which lies between $h\min f$ and $h\max f$ on $[x, x+h]$; divide by $h$ and let $h \to 0$, using continuity.
- **Theorem 4.8 (FTC, part 2).** If $F' = f$ on $[a, b]$, then $\int_a^b f(x)\,dx = F(b) - F(a)$ (label `eq:ftc2`).
  Intuition: total change equals the sum of instantaneous changes.
  Dropdown "Sketch proof": $G - F$ has zero derivative, so is constant; evaluate at $a$ where $G(a) = 0$.
- **Corollary 4.9 (Variable limits).** $\frac{d}{dx}\int_{\alpha(x)}^{\beta(x)} f(u)\,du = f(\beta(x))\beta'(x) - f(\alpha(x))\alpha'(x)$. Dropdown: write as $F(\beta) - F(\alpha)$ and apply the chain rule (Theorem 1.5).
- **Remark: net change.** Theorem 4.8 with $f = N'$ reads $N(T) - N(0) = \int_0^T N'(t)\,dt$: integrating a growth rate gives the change in population.

### 6. Improper integrals and AUC
- **Definition 4.10 (Improper integral).** $\int_a^\infty f = \lim_{T\to\infty}\int_a^T f$ when the limit exists.
- **Example 4.11 (AUC of a single dose).** For $C(t) = C_0 e^{-kt}$, $\text{AUC} = \int_0^\infty C_0 e^{-kt}\,dt = C_0/k$ (label `eq:auc`). Interpretation sentence: halving the elimination rate doubles exposure. Dropdown with the limit.
- **Python dropdown** "Python: Riemann sums converge to the AUC": right-endpoint sums for $n = 10, 100, 1000$ on $[0, 40]$ with $C_0 = 10$, $k = 0.5$, plus `scipy.integrate.quad`; sentence: values approach $C_0/k = 20$.
- **Example 4.12.** $\frac{d}{dx}\int_0^{x^2} e^{-u^2}\,du = 2xe^{-x^4}$ — even though the integral itself has no elementary formula (pointer to Lesson 5's closing remark and Lesson 22).

### 7. Exercises
- **Exercise 4.13.** $\int_1^4 \sqrt{x}\,dx$. Solution $14/3$.
- **Exercise 4.14.** Average value of $\sin t$ on $[0, \pi]$, and a $c$ promised by Theorem 4.5. Solution $2/\pi$; $c = \arcsin(2/\pi) \approx 0.690$ (or $\pi - 0.690$).
- **Exercise 4.15.** Show $\frac{d}{dx}\int_x^{2x}\frac{du}{u} = 0$ for $x > 0$ using Corollary 4.9, then explain why directly. Solution: $\frac{2}{2x} - \frac{1}{x} = 0$; the integral equals $\ln 2$ for every $x$.

### Closing remark
"Theorem 4.8 turns integration into the search for antiderivatives. Lesson 5 collects the techniques for finding them, and Lesson 12 uses them to solve differential equations."

---

## Lesson 05 — Techniques of Integration

- File `_lessons/05-integration-techniques.md`, slug `integration-techniques`, `lesson_order: 5`
- Excerpt: "Substitution, integration by parts and partial fractions."
- Used later by: 12 (logistic solution via \eqref{eq:logistic-pf}), 13, 41.

### 1. Motivation
Solving the logistic equation (Lesson 12) needs $\int \frac{dN}{N(K-N)}$; the mean time a
drug molecule spends in the body needs $\int t e^{-kt}\,dt$. Neither is in a table of
standard antiderivatives, but each reduces to one by a systematic trick. Each technique
here is a differentiation rule run backwards.

### 2. Substitution
- **Theorem 5.1 (Integration by substitution).** $\int f(g(x))g'(x)\,dx = \int f(u)\,du$ with $u = g(x)$; for definite integrals $\int_a^b f(g(x))g'(x)\,dx = \int_{g(a)}^{g(b)} f(u)\,du$ (label `eq:substitution`).
  Intuition: the chain rule in reverse; the limits move with the variable.
  Dropdown "Sketch proof": if $F' = f$ then $\frac{d}{dx}F(g(x)) = f(g(x))g'(x)$ by the chain rule; apply Theorem 4.8.
- **Example 5.2.** $\int xe^{-x^2}\,dx = -\tfrac12 e^{-x^2} + C$ ($u = -x^2$).
- **Example 5.3.** $\int_0^T \frac{re^{rt}}{1+e^{rt}}\,dt = \ln\frac{1+e^{rT}}{2}$ ($u = 1 + e^{rt}$). Dropdown with changed limits $u: 2 \to 1 + e^{rT}$.
- **Remark: choosing $u$.** Look for a function whose derivative also appears (up to a constant).

### 3. Integration by parts
- **Theorem 5.4 (Integration by parts).** $\int u\,v'\,dx = uv - \int u'\,v\,dx$ (label `eq:parts`). Intuition: the product rule in reverse — trade one integral for a (hopefully) easier one.
  Dropdown "Sketch proof": integrate $(uv)' = u'v + uv'$ and rearrange.
- **Example 5.5 (Mean residence time).** For $C(t) = C_0e^{-kt}$, $\text{MRT} = \frac{\int_0^\infty tC\,dt}{\int_0^\infty C\,dt} = \frac{1}{k}$. Dropdown: parts with $u = t$, $v' = e^{-kt}$ gives $\int_0^\infty te^{-kt}\,dt = 1/k^2$; denominator is \eqref{eq:auc}'s value $C_0/k$ from Lesson 4 (refer as Example 4.11, labels do not cross pages). Interpretation: a molecule stays $1/k$ on average.
- **Python dropdown** "Python: check the mean residence time": `quad` both integrals for $k = 0.5$; sentence: ratio is $2 = 1/k$.
- **Example 5.6.** $\int \ln x\,dx = x\ln x - x + C$ (take $v' = 1$).
- **Remark: which part to differentiate.** Choose $u$ so that $u'$ is simpler (polynomials, logarithms); repeated parts for $x^n e^{x}$.

### 4. Partial fractions
- **Theorem 5.7 (Partial fraction decomposition).** A proper rational function $P/Q$ splits into a sum of terms, one per factor of $Q$: $\frac{A}{x-a}$ for each distinct linear factor; $\frac{A_1}{x-a} + \cdots + \frac{A_m}{(x-a)^m}$ for a repeated factor $(x-a)^m$; $\frac{Bx + C}{x^2 + px + q}$ for an irreducible quadratic. Present the forms as a Markdown table.
  Intuition: undo "adding fractions over a common denominator".
  Dropdown "How to find the constants": multiply through by $Q$, then substitute roots ("cover-up") or compare coefficients. One line: existence is proved in algebra courses.
- **Example 5.8 (The logistic integral).** $\frac{1}{N(K-N)} = \frac{1}{K}\left(\frac{1}{N} + \frac{1}{K-N}\right)$, so
  $\int \frac{dN}{N(K-N)} = \frac{1}{K}\ln\left\lvert\frac{N}{K-N}\right\rvert + C$ (label `eq:logistic-pf`).
  Dropdown "Show step-by-step": $1 = A(K-N) + BN$; $N = 0$ gives $A = 1/K$, $N = K$ gives $B = 1/K$; note $\int \frac{dN}{K-N} = -\ln\lvert K-N \rvert$ (sign!).
  Forward pointer: Lesson 12 completes the logistic solution from here.
- **Example 5.9 (Repeated factor).** $\frac{1}{x^2(x+1)} = -\frac{1}{x} + \frac{1}{x^2} + \frac{1}{x+1}$, so the integral is $\ln\left\lvert\frac{x+1}{x}\right\rvert - \frac{1}{x} + C$. Dropdown: check by recombining over $x^2(x+1)$.
- **Remark: improper rational functions.** If $\deg P \ge \deg Q$, polynomial-divide first.

### 5. Putting it together
- **Example 5.10 (Oral dosing).** After an oral dose, $C(t) = A(e^{-k_e t} - e^{-k_a t})$ with $k_a > k_e$. Find the AUC and the time of peak concentration. Answers: $\text{AUC} = A\left(\frac{1}{k_e} - \frac{1}{k_a}\right)$; $t_{\max} = \frac{\ln(k_a/k_e)}{k_a - k_e}$. Dropdown "Show step-by-step" for both. Forward pointer: this curve (the Bateman function) is derived in Lesson 41.
- **Remark: when no technique works.** Some integrals have no elementary antiderivative ($e^{-x^2}$, $\sqrt{1+\cos^2 x}$, $\sin x / x$). Then we integrate numerically (`scipy.integrate.quad`) or define a new function — the error function $\operatorname{erf}$ appears in Lesson 22.

### 6. Exercises
- **Exercise 5.11.** $\int \frac{x}{1+x^2}\,dx$. Solution $\tfrac12\ln(1+x^2) + C$.
- **Exercise 5.12.** $\int x^2 e^x\,dx$. Solution $e^x(x^2 - 2x + 2) + C$ (parts twice).
- **Exercise 5.13.** $\int_1^2 \frac{dx}{x(x+1)}$. Solution $\ln(4/3)$.

### Closing remark
"These three techniques, together with the Fundamental Theorem (Theorem 4.8), are all the integration needed to solve the separable and linear ODEs of Chapter 03."

No figure is planned for this lesson; add one only if a reviewer wants the oral-dosing curve shown (blue curve, peak marked in pink).
