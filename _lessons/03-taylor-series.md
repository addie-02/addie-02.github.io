---
title: "Taylor Series"
collection: lessons
permalink: /lessons/taylor-series/
chapter: "01. Foundations of Calculus"
chapter_order: 1
lesson_order: 3
excerpt: "Approximating functions by polynomials, the remainder term, and the standard series."
---

## 1. Motivation

Logistic growth, $$f(N) = rN(1 - N/K)$$, is nonlinear. Yet when the population is tiny, the term $$N/K$$ is negligible and the growth rate is almost exactly $$rN$$ — the population grows exponentially. Near carrying capacity a different simple description takes over.

Replacing a complicated function by a simple polynomial near a chosen point is the most-used approximation in mathematical modelling. It underlies stability analysis, numerical schemes for differential equations, and the behaviour of drugs at low concentration. Two questions come with it: *how good* is the approximation, and *how far* from the chosen point can we trust it?

## 2. The best straight line

The tangent line from Lesson 1 already approximates a function near a point: it has the right value and the right slope there.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 3.1 (Linear Approximation)</span>
Let $$f$$ be differentiable at $$a$$. The **linear approximation** (or **linearisation**) of $$f$$ at $$a$$ is

$$
\begin{equation}
L(x) = f(a) + f'(a)(x - a).
\label{eq:linearisation}
\end{equation}
$$

It is the tangent line at $$a$$, used as a stand-in for $$f$$ at nearby $$x$$.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 3.2</span>
Estimate $$\sqrt{4.1}$$ using \eqref{eq:linearisation} with $$a = 4$$. The result is $$L(4.1) = 2.025$$, against the true value $$2.02485\ldots$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
With $$f(x) = \sqrt{x}$$, $$f'(x) = \dfrac{1}{2\sqrt{x}}$$, so $$f(4) = 2$$ and $$f'(4) = \tfrac14$$. Then $$L(4.1) = 2 + \tfrac14(0.1) = 2.025$$.
</details>

<details class="dropdown-box" markdown="1">
<summary>Why is it an overestimate?</summary>
$$f''(x) = -\tfrac14 x^{-3/2} < 0$$, so $$\sqrt{x}$$ is concave (Lesson 2) and its tangent line lies above the curve.
</details>
</div>

## 3. Taylor polynomials

A straight line matches the value and slope of $$f$$. Matching the curvature and higher derivatives as well should give a better fit.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 3.3 (Taylor Polynomial)</span>
Let $$f$$ be $$n$$ times differentiable at $$a$$. The **Taylor polynomial of degree $$n$$** of $$f$$ about $$a$$ is

$$
\begin{equation}
T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \cdots + \frac{f^{(n)}(a)}{n!}(x-a)^n.
\label{eq:taylor-poly}
\end{equation}
$$

</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: notation</span>
$$T_1$$ is the linear approximation \eqref{eq:linearisation}. By convention $$0! = 1$$ and $$f^{(0)} = f$$. When $$a = 0$$, $$T_n$$ is often called a **Maclaurin polynomial**.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 3.4 (Derivatives Match)</span>
For $$k = 0, 1, \ldots, n$$,

$$
T_n^{(k)}(a) = f^{(k)}(a).
$$

So $$T_n$$ is the degree-$$n$$ polynomial that agrees with $$f$$, and with its first $$n$$ derivatives, at the point $$a$$.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Differentiate the term $$(x-a)^j$$ exactly $$k$$ times and set $$x = a$$. If $$j < k$$ the term has been differentiated away; if $$j > k$$ a factor $$(x-a)$$ remains and vanishes at $$x = a$$. Only $$j = k$$ survives, giving $$k!$$, which cancels the $$k!$$ in the denominator of \eqref{eq:taylor-poly} and leaves $$f^{(k)}(a)$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 3.5</span>
The Taylor polynomial of degree 3 of $$e^x$$ about $$a = 0$$ is

$$
T_3(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}.
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Every derivative of $$e^x$$ is $$e^x$$ (Example 2.6 with $$k = 1$$), so $$f^{(k)}(0) = 1$$ for all $$k$$, and the coefficients in \eqref{eq:taylor-poly} are $$1/k!$$.
</details>
</div>

<div class="figure-with-text">
  <img src="{{ site.baseurl }}/images/lessons/03-taylor-series-fig1.svg" alt="Graph of e to the x with its first, second and third degree Taylor polynomials about zero, which follow the curve over a wider interval as the degree increases">
  <div class="figure-explanation">
    <p>
      The <span style="color:#222831;">black curve</span> is \(e^x\). The <span style="color:#648fff;">blue line</span> is \(T_1\), the <span style="color:#fe6100;">orange parabola</span> is \(T_2\), and the <span style="color:#dc267f;">pink cubic</span> is \(T_3\).
    </p>
    <p>
      All three agree with \(e^x\) at \(x = 0\). Each extra term keeps the polynomial close to the curve over a wider interval, but every one of them eventually drifts away as \(\lvert x \rvert\) grows.
    </p>
  </div>
</div>

## 4. How big is the error?

An approximation is only useful if we can say how wrong it might be. Taylor's theorem gives an exact formula for the error.

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 3.6 (Taylor's Theorem with Lagrange Remainder)</span>
Suppose $$f^{(n+1)}$$ exists on an interval containing $$a$$ and $$x$$. Then $$f(x) = T_n(x) + R_n(x)$$, where

$$
\begin{equation}
R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}
\label{eq:lagrange-remainder}
\end{equation}
$$

for some $$\xi$$ between $$a$$ and $$x$$. The error looks like the *next* term of the polynomial, with the derivative evaluated somewhere in between; it shrinks like $$(x-a)^{n+1}$$ as $$x \to a$$.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Fix $$x$$ and define, for $$t$$ between $$a$$ and $$x$$,

$$
F(t) = f(x) - \sum_{k=0}^{n} \frac{f^{(k)}(t)}{k!}(x-t)^k - M(x-t)^{n+1},
$$

with the constant $$M$$ chosen so that $$F(a) = 0$$. Also $$F(x) = 0$$, since every term except $$f(x) - f(x)$$ vanishes. By Rolle's theorem there is a $$\xi$$ between $$a$$ and $$x$$ with $$F'(\xi) = 0$$. When the sum is differentiated, almost everything cancels in pairs, leaving

$$
F'(t) = -\frac{f^{(n+1)}(t)}{n!}(x-t)^n + M(n+1)(x-t)^n.
$$

Setting $$F'(\xi) = 0$$ gives $$M = f^{(n+1)}(\xi)/(n+1)!$$, and $$F(a) = 0$$ is then exactly \eqref{eq:lagrange-remainder}. The case $$n = 0$$ is the mean value theorem.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 3.7</span>
Bound the error in approximating $$e^{0.5}$$ by $$T_3(0.5) = 1.645833$$. Theorem 3.6 gives $$\lvert R_3 \rvert \le e^{0.5}(0.5)^4/24 \approx 0.0043$$. The actual error is $$1.648721 - 1.645833 \approx 0.0029$$, safely inside the bound.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Here $$f^{(4)}(\xi) = e^{\xi}$$ with $$0 \le \xi \le 0.5$$, so $$f^{(4)}(\xi) \le e^{0.5}$$. Then

$$
\lvert R_3(0.5) \rvert \le \frac{e^{0.5}}{4!}(0.5)^4 = \frac{1.6487 \times 0.0625}{24} \approx 0.0043.
$$

</details>
</div>

<details class="dropdown-box" markdown="1">
<summary>Python: error of the Taylor polynomial against the bound</summary>

```python
import math

x = 0.5
for n in range(1, 7):
    Tn = sum(x**k / math.factorial(k) for k in range(n + 1))
    error = math.exp(x) - Tn
    bound = math.exp(x) * x**(n + 1) / math.factorial(n + 1)
    print(f"n = {n}:  error = {error:.2e},  bound = {bound:.2e}")
```

The bound from Theorem 3.6 always sits above the true error, and both fall rapidly as $$n$$ increases.
</details>

## 5. Taylor series

Letting the degree go to infinity gives a power series.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 3.8 (Taylor Series)</span>
If $$f$$ has derivatives of every order at $$a$$, its **Taylor series** about $$a$$ is

$$
\sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(x-a)^k.
$$

The series **represents** $$f$$ at those $$x$$ for which $$R_n(x) \to 0$$ as $$n \to \infty$$.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 3.9 (Standard Maclaurin Series)</span>

| Function | Series | Valid for |
| --- | --- | --- |
| $$e^x$$ | $$1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \cdots$$ | all $$x$$ |
| $$\sin x$$ | $$x - \dfrac{x^3}{3!} + \dfrac{x^5}{5!} - \cdots$$ | all $$x$$ |
| $$\cos x$$ | $$1 - \dfrac{x^2}{2!} + \dfrac{x^4}{4!} - \cdots$$ | all $$x$$ |
| $$\dfrac{1}{1-x}$$ | $$1 + x + x^2 + x^3 + \cdots$$ | $$-1 < x < 1$$ |
| $$\ln(1+x)$$ | $$x - \dfrac{x^2}{2} + \dfrac{x^3}{3} - \cdots$$ | $$-1 < x \le 1$$ |
| $$(1+x)^{\alpha}$$ | $$1 + \alpha x + \dfrac{\alpha(\alpha-1)}{2!}x^2 + \cdots$$ | $$-1 < x < 1$$ |

Each series comes straight from Definition 3.3; the final column says where the remainder dies away so that the series equals the function.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof for the exponential</summary>
For any fixed $$x$$, \eqref{eq:lagrange-remainder} gives $$\lvert R_n(x) \rvert \le e^{\lvert x \rvert}\dfrac{\lvert x \rvert^{n+1}}{(n+1)!}$$. Factorials grow faster than powers, so this tends to $$0$$ as $$n \to \infty$$. The other rows are handled similarly, or from the geometric series.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: radius of convergence</span>
A Taylor series need not converge everywhere. The series for $$\ln(1+x)$$ converges only for $$-1 < x \le 1$$: beyond $$x = 1$$ its partial sums swing ever more wildly, even though $$\ln(1+x)$$ itself is perfectly well behaved there.

<details class="dropdown-box" markdown="1">
<summary>Python: partial sums of ln(1 + x)</summary>

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-0.9, 1.5, 400)
plt.plot(x, np.log(1 + x), color="#222831", lw=2.2, label="ln(1 + x)")
for n, colour in zip([2, 5, 10, 20], ["#648fff", "#785ef0", "#dc267f", "#fe6100"]):
    Sn = sum((-1)**(k + 1) * x**k / k for k in range(1, n + 1))
    plt.plot(x, Sn, color=colour, lw=1.5, label=f"{n} terms")
plt.ylim(-2.5, 2.5)
plt.legend()
plt.show()
```

The partial sums close in on $$\ln(1+x)$$ for $$x \le 1$$ and fan out for $$x > 1$$.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: smooth is not enough</span>
The function $$f(x) = e^{-1/x^2}$$ (with $$f(0) = 0$$) has derivatives of every order at $$0$$, and all of them equal $$0$$. Its Maclaurin series is therefore identically zero, which agrees with $$f$$ only at $$x = 0$$. A function can be infinitely differentiable without being equal to its Taylor series.
</div>

## 6. Taylor series in mathematical biology

<div class="example-box" markdown="1">
<span class="box-title">Example 3.10 (Linearising Logistic Growth near Carrying Capacity)</span>
For $$\dfrac{dN}{dt} = f(N) = rN\left(1 - \dfrac{N}{K}\right)$$, write $$N = K + n$$ with $$n$$ small. Since $$f(K) = 0$$ and $$f'(K) = -r$$, the linear approximation gives

$$
\frac{dn}{dt} \approx -r\,n.
$$

Small deviations from the carrying capacity therefore shrink exponentially at rate $$r$$: the population returns to $$K$$ after a small disturbance.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
$$f'(N) = r\left(1 - \dfrac{2N}{K}\right)$$, so $$f'(K) = -r$$. Because $$K$$ is constant, \eqref{eq:linearisation} gives

$$
\begin{aligned}
\frac{dn}{dt} = \frac{dN}{dt} &= f(K + n) \\
&\approx f(K) + f'(K)\,n = -rn.
\end{aligned}
$$

</details>

This calculation is *linear stability analysis*, the subject of Lesson 26.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 3.11 (Saturating Uptake at Low Concentration)</span>
Many biological uptake and elimination processes saturate, with rate $$\dfrac{VC}{K_m + C}$$ at concentration $$C$$. When $$C \ll K_m$$,

$$
\frac{VC}{K_m + C} = \frac{V}{K_m}C - \frac{V}{K_m^2}C^2 + \cdots
$$

so at low concentrations the rate is approximately proportional to $$C$$: saturating kinetics look linear.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Factor out $$K_m$$: $$\dfrac{VC}{K_m + C} = \dfrac{VC}{K_m}\cdot\dfrac{1}{1 + C/K_m}$$. The geometric series of Theorem 3.9 with $$x = -C/K_m$$ gives

$$
\frac{1}{1 + C/K_m} = 1 - \frac{C}{K_m} + \frac{C^2}{K_m^2} - \cdots,
$$

valid for $$C < K_m$$. Multiply out.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 3.12 (Finite Differences)</span>
Taylor series turn derivatives into differences of function values, which a computer can evaluate. For small $$h$$,

$$
f'(x) = \frac{f(x+h) - f(x-h)}{2h} + O(h^2),
$$

$$
\begin{equation}
f''(x) = \frac{f(x+h) - 2f(x) + f(x-h)}{h^2} + O(h^2).
\label{eq:second-difference}
\end{equation}
$$

<details class="dropdown-box" markdown="1">
<summary>Show derivation</summary>
Expand to fourth order about $$x$$:

$$
f(x \pm h) = f(x) \pm h f'(x) + \frac{h^2}{2}f''(x) \pm \frac{h^3}{6}f'''(x) + \frac{h^4}{24}f^{(4)}(x) + \cdots
$$

Subtracting the two expansions cancels the even terms,

$$
\begin{aligned}
f(x+h) - f(x-h) &= 2hf'(x) \\
&\quad + \frac{h^3}{3}f'''(x) + \cdots,
\end{aligned}
$$

so divide by $$2h$$. Adding them cancels the odd terms,

$$
\begin{aligned}
f(x+h) + f(x-h) &= 2f(x) + h^2 f''(x) \\
&\quad + \frac{h^4}{12}f^{(4)}(x) + \cdots,
\end{aligned}
$$

so rearrange and divide by $$h^2$$.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: big-O notation</span>
$$O(h^2)$$ stands for "a quantity bounded by a constant times $$h^2$$ as $$h \to 0$$". Halving $$h$$ roughly quarters the error of both formulas in Example 3.12.
</div>

## 7. Exercises

<div class="example-box" markdown="1">
<span class="box-title">Exercise 3.13</span>
Write down the Maclaurin series of $$\cos x$$ up to the $$x^4$$ term and use it to estimate $$\cos(0.2)$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
From Theorem 3.9, $$\cos x \approx 1 - \dfrac{x^2}{2} + \dfrac{x^4}{24}$$. At $$x = 0.2$$,

$$
\begin{aligned}
\cos(0.2) &\approx 1 - 0.02 + 0.0000667 \\
&= 0.9800667.
\end{aligned}
$$

The true value is $$0.9800666\ldots$$
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 3.14</span>
Find $$T_2$$ for $$\ln x$$ about $$a = 1$$, use it to estimate $$\ln 1.1$$, and bound the error with Theorem 3.6.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$f(1) = 0$$, $$f'(1) = 1$$, $$f''(1) = -1$$, so $$T_2(x) = (x-1) - \tfrac12(x-1)^2$$ and $$T_2(1.1) = 0.1 - 0.005 = 0.095$$. The true value is $$0.09531\ldots$$

For the bound, $$f'''(\xi) = 2/\xi^3 \le 2$$ for $$\xi \in [1, 1.1]$$, so $$\lvert R_2 \rvert \le \dfrac{2}{3!}(0.1)^3 = 0.00033$$. The actual error, $$0.00031$$, is within it.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 3.15</span>
A drug is eliminated so that its concentration is $$C(t) = C_0e^{-kt}$$. Show that the fraction of the dose eliminated by time $$t$$ is approximately $$kt$$ when $$kt$$ is small. How large is the relative error of this approximation when $$kt = 0.1$$?

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
The fraction eliminated is $$1 - C(t)/C_0 = 1 - e^{-kt}$$. By Theorem 3.9, $$1 - e^{-kt} = kt - \dfrac{(kt)^2}{2} + \cdots \approx kt$$. At $$kt = 0.1$$ the exact fraction is $$0.09516$$, so the approximation $$0.1$$ is about $$5\%$$ too large — roughly the size of the first neglected term, $$(kt)^2/2 = 0.005$$, relative to $$0.1$$.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: where Taylor series appear next</span>
Taylor's theorem returns throughout the course. Lesson 7 extends the linear approximation to functions of two variables, Lesson 25 turns \eqref{eq:second-difference} into numerical schemes for partial differential equations, and Lessons 26 and 28 use the linear term to decide whether equilibria are stable.
</div>
