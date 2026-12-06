---
title: "Integration and the Fundamental Theorem"
collection: lessons
permalink: /lessons/integration/
chapter: "01. Foundations of Calculus"
chapter_order: 1
lesson_order: 4
excerpt: "Riemann sums, definite and indefinite integrals, and the Fundamental Theorem of Calculus."
---

## 1. Motivation

Models usually specify *rates*: how fast a population grows, how fast a drug is cleared. Experiments often measure *totals*: how many individuals were born over a season, how much drug a patient was exposed to.

Pharmacologists summarise exposure by the **area under the concentration curve** (AUC). If the blood concentration is $$C(t)$$, then over a short interval $$\Delta t$$ the exposure is about $$C(t)\,\Delta t$$, and the total is the sum of these pieces. Integration is that summing process made exact, and the Fundamental Theorem of Calculus shows it is the reverse of differentiation.

## 2. Area as a limit of sums

The idea is to fill the region under a curve with thin rectangles and let their width shrink to zero.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 4.1 (Riemann Sum and Definite Integral)</span>
Divide $$[a, b]$$ into $$n$$ strips of width $$\Delta x = (b - a)/n$$ and choose a sample point $$x_i^*$$ in the $$i$$th strip. The sum $$\sum_{i=1}^{n} f(x_i^*)\,\Delta x$$ is a **Riemann sum**. If these sums approach the same limit however the sample points are chosen, that limit is the **definite integral**

$$
\begin{equation}
\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i^*)\,\Delta x,
\label{eq:riemann}
\end{equation}
$$

and $$f$$ is said to be **integrable** on $$[a, b]$$. Each term is the area of a thin rectangle; the integral is the total area as the rectangles become infinitely thin.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: signed area and integrability</span>
Where $$f < 0$$ the rectangles have negative height, so the integral measures *signed* area: area above the axis minus area below it. Every continuous function on a closed interval is integrable; the proof belongs to analysis courses.
</div>

<div class="figure-with-text">
  <img src="{{ site.baseurl }}/images/lessons/04-integration-fig1.svg" alt="Exponentially decaying drug concentration curve with eight rectangles beneath it approximating the area under the curve">
  <div class="figure-explanation">
    <p>
      The <span style="color:#648fff;">blue curve</span> is a drug concentration \(C(t) = 10e^{-0.5t}\). The <span style="color:#fe6100;">orange rectangles</span> form a Riemann sum with \(n = 8\), using the right-hand end of each strip as the sample point.
    </p>
    <p>
      Because \(C\) is decreasing, every rectangle sits under the curve and the sum underestimates the area. As \(n\) grows the gaps shrink and the sum approaches the integral.
    </p>
  </div>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 4.2</span>
Using right-endpoint Riemann sums, $$\displaystyle\int_0^1 x^2\,dx = \frac{1}{3}$$.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
With $$\Delta x = 1/n$$ and $$x_i^* = i/n$$,

$$
\sum_{i=1}^{n}\left(\frac{i}{n}\right)^2\frac{1}{n} = \frac{1}{n^3}\sum_{i=1}^{n} i^2 = \frac{1}{n^3}\cdot\frac{n(n+1)(2n+1)}{6} = \frac{(n+1)(2n+1)}{6n^2},
$$

using the standard formula for the sum of squares. As $$n \to \infty$$ this tends to $$\tfrac{2}{6} = \tfrac13$$.
</details>
</div>

## 3. Properties of the integral

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 4.3 (Properties of the Definite Integral)</span>
For integrable $$f, g$$ and constants $$\alpha, \beta$$:


$$
\begin{aligned}
&\text{1.} \quad \int_a^b \left[\alpha f(x) + \beta g(x)\right]dx \\
&\qquad = \alpha\int_a^b f(x)\,dx + \beta\int_a^b g(x)\,dx; \\[6pt]
&\text{2.} \quad \int_a^b f(x)\,dx + \int_b^c f(x)\,dx \\
&\qquad = \int_a^c f(x)\,dx; \\[6pt]
&\text{3.} \quad \int_b^a f(x)\,dx = -\int_a^b f(x)\,dx; \\[6pt]
&\text{4.} \quad \text{if } f(x) \le g(x) \text{ on } [a, b], \text{ then} \\
&\qquad \int_a^b f(x)\,dx \le \int_a^b g(x)\,dx.
\end{aligned}
$$

Each property holds for every Riemann sum, so it survives the limit in \eqref{eq:riemann}.
</div>

<div class="definition-box" markdown="1">
<span class="box-title">Definition 4.4 (Average Value)</span>
The **average value** of $$f$$ on $$[a, b]$$ is

$$
\bar{f} = \frac{1}{b - a}\int_a^b f(x)\,dx.
$$

It is the height of the rectangle on $$[a, b]$$ with the same area as the region under $$f$$.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 4.5 (Mean Value Theorem for Integrals)</span>
If $$f$$ is continuous on $$[a, b]$$, there is a $$c \in [a, b]$$ with $$f(c) = \bar{f}$$. A continuous curve must pass through its own average height.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Let $$m$$ and $$M$$ be the minimum and maximum of $$f$$ on $$[a, b]$$. Property 4 of Theorem 4.3 gives $$m(b-a) \le \int_a^b f \le M(b-a)$$, so $$m \le \bar{f} \le M$$. A continuous function takes every value between its minimum and maximum (the intermediate value theorem), so it takes the value $$\bar{f}$$ somewhere.
</details>
</div>

## 4. Antiderivatives

Computing every integral from Riemann sums would be impractical. The way round this starts with reversing differentiation.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 4.6 (Antiderivative and Indefinite Integral)</span>
A function $$F$$ with $$F'(x) = f(x)$$ is an **antiderivative** of $$f$$. The **indefinite integral** collects all of them:

$$
\int f(x)\,dx = F(x) + C,
$$

where $$C$$ is an arbitrary constant. Any two antiderivatives differ by a constant, because their difference has zero derivative.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: standard antiderivatives</span>
Each line below follows from reading a rule of Lesson 1 backwards.

| $$f(x)$$ | $$\displaystyle\int f(x)\,dx$$ |
| --- | --- |
| $$x^n$$, $$n \ne -1$$ | $$\dfrac{x^{n+1}}{n+1} + C$$ |
| $$\dfrac{1}{x}$$ | $$\ln\lvert x \rvert + C$$ |
| $$e^{kx}$$, $$k \ne 0$$ | $$\dfrac{1}{k}e^{kx} + C$$ |
| $$\sin x$$ | $$-\cos x + C$$ |
| $$\cos x$$ | $$\sin x + C$$ |
| $$\dfrac{1}{1+x^2}$$ | $$\arctan x + C$$ |

</div>

## 5. The Fundamental Theorem of Calculus

The two halves of calculus — rates and totals — are inverse operations.

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 4.7 (Fundamental Theorem of Calculus, Part 1)</span>
If $$f$$ is continuous on $$[a, b]$$, the accumulated area $$G(x) = \displaystyle\int_a^x f(u)\,du$$ is differentiable, with

$$
\begin{equation}
G'(x) = f(x).
\label{eq:ftc1}
\end{equation}
$$

The rate at which area accumulates equals the height of the curve at the moving right-hand edge.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
By property 2 of Theorem 4.3, $$G(x+h) - G(x) = \int_x^{x+h} f(u)\,du$$. If $$m_h$$ and $$M_h$$ are the minimum and maximum of $$f$$ on $$[x, x+h]$$, property 4 gives

$$
m_h \le \frac{G(x+h) - G(x)}{h} \le M_h.
$$

As $$h \to 0$$, continuity forces both $$m_h$$ and $$M_h$$ to $$f(x)$$, so the difference quotient is squeezed to $$f(x)$$.
</details>
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 4.8 (Fundamental Theorem of Calculus, Part 2)</span>
If $$f$$ is continuous on $$[a, b]$$ and $$F$$ is any antiderivative of $$f$$, then

$$
\begin{equation}
\int_a^b f(x)\,dx = F(b) - F(a).
\label{eq:ftc2}
\end{equation}
$$

The total change in $$F$$ over the interval is the sum of all its instantaneous changes. This is why integrals are evaluated with antiderivatives rather than Riemann sums.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
By Theorem 4.7, $$G(x) = \int_a^x f(u)\,du$$ is also an antiderivative of $$f$$, so $$G - F$$ has zero derivative and is a constant $$c$$. Since $$G(a) = 0$$, $$c = -F(a)$$. Then $$\int_a^b f = G(b) = F(b) - F(a)$$.
</details>
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Corollary 4.9 (Variable Limits)</span>
If $$f$$ is continuous and $$\alpha, \beta$$ are differentiable,

$$
\frac{d}{dx}\int_{\alpha(x)}^{\beta(x)} f(u)\,du = f(\beta(x))\,\beta'(x) - f(\alpha(x))\,\alpha'(x).
$$

Moving either limit changes the area at a rate equal to the height of the curve there, scaled by how fast that limit moves.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
With $$F' = f$$, \eqref{eq:ftc2} gives

$$
\begin{aligned}
\int_{\alpha(x)}^{\beta(x)} f(u)\,du &= F(\beta(x)) \\
&\quad - F(\alpha(x)).
\end{aligned}
$$

Differentiate with the chain rule (Theorem 1.5).
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: net change</span>
Applied to a population $$N(t)$$, \eqref{eq:ftc2} reads

$$
N(T) - N(0) = \int_0^T \frac{dN}{dt}\,dt.
$$

Integrating a growth rate over time gives the net change in population — births minus deaths, plus immigration minus emigration.
</div>

## 6. Improper integrals and drug exposure

A single dose of drug is never completely cleared in finite time under exponential elimination, so the total exposure is an integral to infinity.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 4.10 (Improper Integral)</span>

$$
\int_a^{\infty} f(x)\,dx = \lim_{T \to \infty}\int_a^T f(x)\,dx,
$$

when this limit exists. The integral is then said to **converge**; otherwise it **diverges**.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 4.11 (Area Under the Curve for a Single Dose)</span>
After a rapid injection, the concentration of many drugs decays as $$C(t) = C_0e^{-kt}$$. The total exposure is

$$
\begin{equation}
\text{AUC} = \int_0^{\infty} C_0e^{-kt}\,dt = \frac{C_0}{k}.
\label{eq:auc}
\end{equation}
$$

Halving the elimination rate $$k$$ doubles the exposure, even though the initial concentration is unchanged.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
An antiderivative of $$C_0e^{-kt}$$ is $$-\dfrac{C_0}{k}e^{-kt}$$, so by \eqref{eq:ftc2}

$$
\int_0^T C_0e^{-kt}\,dt = \frac{C_0}{k}\left(1 - e^{-kT}\right) \to \frac{C_0}{k} \quad \text{as } T \to \infty.
$$

</details>
</div>

<details class="dropdown-box" markdown="1">
<summary>Python: Riemann sums converge to the AUC</summary>

```python
import numpy as np
from scipy.integrate import quad

C0, k, T = 10.0, 0.5, 40.0

def C(t):
    return C0 * np.exp(-k * t)

for n in [10, 100, 1000]:
    dt = T / n
    t_right = np.arange(1, n + 1) * dt
    print(n, np.sum(C(t_right)) * dt)

print("quad:", quad(C, 0, np.inf)[0], " exact:", C0 / k)
```

The Riemann sums increase towards $$20$$, and the numerical integral matches $$C_0/k = 20$$ from \eqref{eq:auc}.
</details>

<div class="example-box" markdown="1">
<span class="box-title">Example 4.12</span>

$$
\frac{d}{dx}\int_0^{x^2} e^{-u^2}\,du = 2x\,e^{-x^4}.
$$

This follows from Corollary 4.9 with $$\alpha(x) = 0$$ and $$\beta(x) = x^2$$, even though the integral itself has no formula in terms of standard functions (Lesson 5 returns to this).
</div>

## 7. Exercises

<div class="example-box" markdown="1">
<span class="box-title">Exercise 4.13</span>
Evaluate $$\displaystyle\int_1^4 \sqrt{x}\,dx$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
An antiderivative is $$\tfrac23 x^{3/2}$$, so the integral is $$\tfrac23(8 - 1) = \tfrac{14}{3}$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 4.14</span>
Find the average value of $$\sin t$$ on $$[0, \pi]$$, and a point $$c$$ promised by Theorem 4.5.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
The average value is

$$
\begin{aligned}
\bar{f} &= \frac{1}{\pi}\int_0^{\pi}\sin t\,dt \\
&= \frac{1}{\pi}\left[-\cos t\right]_0^{\pi} \\
&= \frac{2}{\pi} \approx 0.637.
\end{aligned}
$$

Solving $$\sin c = 2/\pi$$ gives $$c = \arcsin(2/\pi) \approx 0.690$$ or $$c = \pi - 0.690 \approx 2.451$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 4.15</span>
Use Corollary 4.9 to show that $$\dfrac{d}{dx}\displaystyle\int_x^{2x}\frac{du}{u} = 0$$ for $$x > 0$$, then explain why directly.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
Corollary 4.9 gives $$\dfrac{1}{2x}\cdot 2 - \dfrac{1}{x}\cdot 1 = 0$$. Directly, $$\int_x^{2x}\dfrac{du}{u} = \ln(2x) - \ln x = \ln 2$$, which does not depend on $$x$$.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: what comes next</span>
Theorem 4.8 turns integration into the search for antiderivatives. Lesson 5 collects the techniques for finding them, and Lesson 12 uses them to solve differential equations.
</div>
