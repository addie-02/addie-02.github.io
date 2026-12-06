---
title: "Techniques of Integration"
collection: lessons
permalink: /lessons/integration-techniques/
chapter: "01. Foundations of Calculus"
chapter_order: 1
lesson_order: 5
excerpt: "Substitution, integration by parts and partial fractions."
---

## 1. Motivation

Solving the logistic equation (Lesson 12) requires the integral $$\displaystyle\int\frac{dN}{N(K - N)}$$. Finding the average time a drug molecule spends in the body requires $$\displaystyle\int t\,e^{-kt}\,dt$$. Neither appears in a table of standard antiderivatives.

Each, however, can be reduced to standard integrals by a systematic method. The three methods in this lesson are differentiation rules run backwards: the chain rule gives substitution, the product rule gives integration by parts, and adding fractions in reverse gives partial fractions.

## 2. Substitution

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 5.1 (Integration by Substitution)</span>
If $$u = g(x)$$ with $$g$$ differentiable, then

$$
\int f(g(x))\,g'(x)\,dx = \int f(u)\,du,
$$

and for definite integrals

$$
\begin{equation}
\int_a^b f(g(x))\,g'(x)\,dx = \int_{g(a)}^{g(b)} f(u)\,du.
\label{eq:substitution}
\end{equation}
$$

This is the chain rule in reverse. In the definite form the limits change with the variable, so there is no need to substitute back.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Let $$F' = f$$. By the chain rule (Theorem 1.5), $$\dfrac{d}{dx}F(g(x)) = f(g(x))\,g'(x)$$, so $$F(g(x))$$ is an antiderivative of the left-hand integrand. Theorem 4.8 then gives $$F(g(b)) - F(g(a))$$, which is also the value of the right-hand side of \eqref{eq:substitution}.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 5.2</span>

$$
\int x\,e^{-x^2}\,dx = -\tfrac12 e^{-x^2} + C.
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Let $$u = -x^2$$, so $$du = -2x\,dx$$ and $$x\,dx = -\tfrac12\,du$$. The integral becomes $$-\tfrac12\int e^u\,du = -\tfrac12 e^u + C$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 5.3</span>

$$
\int_0^T \frac{r\,e^{rt}}{1 + e^{rt}}\,dt = \ln\left(\frac{1 + e^{rT}}{2}\right).
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Let $$u = 1 + e^{rt}$$, so $$du = r\,e^{rt}\,dt$$. The limits move from $$t = 0, T$$ to $$u = 2, 1 + e^{rT}$$, and by \eqref{eq:substitution} the integral is $$\displaystyle\int_2^{1 + e^{rT}}\frac{du}{u} = \ln(1 + e^{rT}) - \ln 2$$.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: choosing the substitution</span>
Look for a function inside the integrand whose derivative also appears as a factor, up to a constant: $$-x^2$$ and $$x$$ in Example 5.2, $$1 + e^{rt}$$ and $$r\,e^{rt}$$ in Example 5.3.
</div>

## 3. Integration by parts

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 5.4 (Integration by Parts)</span>
For differentiable $$u$$ and $$v$$,

$$
\begin{equation}
\int u\,v'\,dx = u\,v - \int u'\,v\,dx,
\label{eq:parts}
\end{equation}
$$

and for definite integrals $$\int_a^b u\,v'\,dx = \big[u\,v\big]_a^b - \int_a^b u'\,v\,dx$$. This is the product rule in reverse: it trades one integral for another, which is useful when the new one is simpler.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
The product rule (Theorem 1.3) gives $$(uv)' = u'v + uv'$$. Integrate both sides and rearrange.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 5.5 (Mean Residence Time)</span>
The **mean residence time** of a drug is the average time a molecule spends in the body, $$\text{MRT} = \dfrac{\int_0^{\infty} t\,C(t)\,dt}{\int_0^{\infty} C(t)\,dt}$$. For $$C(t) = C_0e^{-kt}$$,

$$
\text{MRT} = \frac{1}{k}.
$$

A molecule therefore stays in the body for $$1/k$$ time units on average.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
For the numerator take $$u = t$$ and $$v' = e^{-kt}$$, so $$u' = 1$$ and $$v = -\tfrac1k e^{-kt}$$. By \eqref{eq:parts},

$$
\int_0^T t\,e^{-kt}\,dt = \left[-\frac{t}{k}e^{-kt}\right]_0^T + \frac{1}{k}\int_0^T e^{-kt}\,dt = -\frac{T}{k}e^{-kT} + \frac{1}{k^2}\left(1 - e^{-kT}\right).
$$

As $$T \to \infty$$, $$Te^{-kT} \to 0$$, so $$\int_0^{\infty} t\,e^{-kt}\,dt = 1/k^2$$ and the numerator is $$C_0/k^2$$. The denominator is $$C_0/k$$ (Example 4.11). Their ratio is $$1/k$$.
</details>
</div>

<details class="dropdown-box" markdown="1">
<summary>Python: check the mean residence time</summary>

```python
import numpy as np
from scipy.integrate import quad

C0, k = 10.0, 0.5
numerator = quad(lambda t: t * C0 * np.exp(-k * t), 0, np.inf)[0]
denominator = quad(lambda t: C0 * np.exp(-k * t), 0, np.inf)[0]
print(numerator / denominator, 1 / k)
```

Both numbers are $$2$$, confirming $$\text{MRT} = 1/k$$ from Example 5.5.
</details>

<div class="example-box" markdown="1">
<span class="box-title">Example 5.6</span>

$$
\int \ln x\,dx = x\ln x - x + C.
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Take $$u = \ln x$$ and $$v' = 1$$, so $$u' = 1/x$$ and $$v = x$$. Then \eqref{eq:parts} gives

$$
\begin{aligned}
&x\ln x - \int x\cdot\frac{1}{x}\,dx \\
&\qquad = x\ln x - x + C.
\end{aligned}
$$

</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: which factor to differentiate</span>
Choose $$u$$ so that $$u'$$ is simpler than $$u$$ — polynomials and logarithms are good choices — and $$v'$$ so that it is easy to integrate. Integrals such as $$\int x^n e^{x}\,dx$$ need parts $$n$$ times, lowering the power of $$x$$ each time.
</div>

## 4. Partial fractions

A rational function such as $$\dfrac{1}{N(K - N)}$$ is hard to integrate as it stands but easy once split into simpler fractions.

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 5.7 (Partial Fraction Decomposition)</span>
Let $$P/Q$$ be a rational function with $$\deg P < \deg Q$$. Then $$P/Q$$ is a sum of simple fractions, one group for each factor of $$Q$$:

| Factor of $$Q$$ | Terms in the decomposition |
| --- | --- |
| $$(x - a)$$ | $$\dfrac{A}{x - a}$$ |
| $$(x - a)^m$$ | $$\dfrac{A_1}{x - a} + \dfrac{A_2}{(x - a)^2} + \cdots + \dfrac{A_m}{(x - a)^m}$$ |
| $$x^2 + px + q$$ with no real roots | $$\dfrac{Bx + C}{x^2 + px + q}$$ |

Partial fractions undo the process of adding fractions over a common denominator.

<details class="dropdown-box" markdown="1">
<summary>How to find the constants</summary>
Multiply both sides by $$Q(x)$$ to clear denominators. Then either substitute the roots of $$Q$$, each of which removes all but one unknown (the "cover-up" method), or expand and compare coefficients of each power of $$x$$. That such a decomposition always exists is proved in algebra courses.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 5.8 (The Logistic Integral)</span>
For constant $$K > 0$$,

$$
\frac{1}{N(K - N)} = \frac{1}{K}\left(\frac{1}{N} + \frac{1}{K - N}\right),
$$

and therefore

$$
\begin{equation}
\int \frac{dN}{N(K - N)} = \frac{1}{K}\ln\left\lvert\frac{N}{K - N}\right\rvert + C.
\label{eq:logistic-pf}
\end{equation}
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Write $$\dfrac{1}{N(K - N)} = \dfrac{A}{N} + \dfrac{B}{K - N}$$, so $$1 = A(K - N) + BN$$. Setting $$N = 0$$ gives $$A = 1/K$$; setting $$N = K$$ gives $$B = 1/K$$.

Integrating term by term, $$\int\dfrac{dN}{N} = \ln\lvert N \rvert$$ and $$\int\dfrac{dN}{K - N} = -\ln\lvert K - N \rvert$$ (substitute $$u = K - N$$ — note the minus sign). Combine the logarithms.
</details>

Lesson 12 uses \eqref{eq:logistic-pf} to solve the logistic equation explicitly.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 5.9 (A Repeated Factor)</span>

$$
\frac{1}{x^2(x + 1)} = -\frac{1}{x} + \frac{1}{x^2} + \frac{1}{x + 1},
\qquad
\int\frac{dx}{x^2(x + 1)} = \ln\left\lvert\frac{x + 1}{x}\right\rvert - \frac{1}{x} + C.
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Theorem 5.7 gives the form $$\dfrac{A_1}{x} + \dfrac{A_2}{x^2} + \dfrac{B}{x + 1}$$, so

$$
\begin{aligned}
1 &= A_1x(x + 1) + A_2(x + 1) \\
&\quad + Bx^2.
\end{aligned}
$$

Setting $$x = 0$$ gives $$A_2 = 1$$; $$x = -1$$ gives $$B = 1$$; comparing coefficients of $$x^2$$ gives $$A_1 + B = 0$$, so $$A_1 = -1$$.

Check by recombining: $$-x(x + 1) + (x + 1) + x^2 = 1$$.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: when the numerator is too large</span>
If $$\deg P \ge \deg Q$$, divide the polynomials first: $$P/Q = S + R/Q$$ with $$\deg R < \deg Q$$. Then apply Theorem 5.7 to $$R/Q$$.
</div>

## 5. Putting it together

<div class="example-box" markdown="1">
<span class="box-title">Example 5.10 (Oral Dosing)</span>
When a drug is swallowed rather than injected, it is absorbed at rate $$k_a$$ and eliminated at rate $$k_e$$, and the blood concentration takes the form

$$
C(t) = A\left(e^{-k_e t} - e^{-k_a t}\right), \qquad k_a > k_e.
$$

Its total exposure and the time of peak concentration are

$$
\text{AUC} = A\left(\frac{1}{k_e} - \frac{1}{k_a}\right),
\qquad
t_{\max} = \frac{\ln(k_a/k_e)}{k_a - k_e}.
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Each exponential integrates exactly as in Example 4.11: $$\int_0^{\infty} e^{-k_e t}\,dt = 1/k_e$$ and $$\int_0^{\infty} e^{-k_a t}\,dt = 1/k_a$$. Subtract and multiply by $$A$$.

At the peak $$C'(t) = 0$$: $$-k_e e^{-k_e t} + k_a e^{-k_a t} = 0$$, so $$e^{(k_a - k_e)t} = k_a/k_e$$. Take logarithms.
</details>

Lesson 41 derives this curve from a model of absorption and elimination.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: when no technique works</span>
Some integrands, such as $$e^{-x^2}$$, $$\sqrt{1 + \cos^2 x}$$ and $$\dfrac{\sin x}{x}$$, have no antiderivative expressible in terms of standard functions. Their integrals are then computed numerically (for example with `scipy.integrate.quad`), or given a name and studied as new functions. The **error function**, built from $$\int e^{-x^2}\,dx$$, appears in the solution of the diffusion equation in Lesson 22.
</div>

## 6. Exercises

<div class="example-box" markdown="1">
<span class="box-title">Exercise 5.11</span>
Evaluate $$\displaystyle\int\frac{x}{1 + x^2}\,dx$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
Substitute $$u = 1 + x^2$$, $$du = 2x\,dx$$: the integral is $$\tfrac12\int\dfrac{du}{u} = \tfrac12\ln(1 + x^2) + C$$. No modulus is needed because $$1 + x^2 > 0$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 5.12</span>
Evaluate $$\displaystyle\int x^2e^x\,dx$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
Parts with $$u = x^2$$, $$v' = e^x$$ gives $$x^2e^x - \int 2xe^x\,dx$$. Parts again with $$u = 2x$$ gives $$\int 2xe^x\,dx = 2xe^x - 2e^x$$. Altogether, $$e^x(x^2 - 2x + 2) + C$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 5.13</span>
Evaluate $$\displaystyle\int_1^2\frac{dx}{x(x + 1)}$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$\dfrac{1}{x(x + 1)} = \dfrac{1}{x} - \dfrac{1}{x + 1}$$, so the integral is

$$
\begin{aligned}
&\big[\ln x - \ln(x + 1)\big]_1^2 \\
&\quad = (\ln 2 - \ln 3) - (0 - \ln 2) \\
&\quad = \ln\frac{4}{3}.
\end{aligned}
$$

</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: what comes next</span>
These three techniques, with the Fundamental Theorem (Theorem 4.8), are all the integration needed to solve the separable and linear differential equations of Chapter 03. Chapter 02 first extends differentiation and integration to functions of several variables.
</div>
