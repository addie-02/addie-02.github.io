---
title: "Critical Points and the Hessian"
collection: lessons
permalink: /lessons/critical-points/
chapter: "02. Multivariable Calculus"
chapter_order: 2
lesson_order: 3
excerpt: "Finding and classifying maxima, minima and saddle points of functions of two variables."
---

## 1. Motivation

Fitting a model to data means choosing the parameters that make the mismatch between model and data as small as possible. Managing a fishery means choosing the effort that makes the sustainable catch as large as possible. Both are optimisation problems, usually in several variables.

In one variable we find extrema by solving $$f'(x) = 0$$ and checking the sign of $$f''(x)$$. In two variables the first step carries over directly, but the second becomes richer: a point can be a minimum in one direction and a maximum in another.

## 2. Extrema and critical points

<div class="definition-box" markdown="1">
<span class="box-title">Definition 8.1 (Local and Global Extrema)</span>
A function $$f$$ of two variables has a **global maximum** at $$(x_0, y_0)$$ if $$f(x_0, y_0) \ge f(x, y)$$ for every $$(x, y)$$ in its domain, and a **local maximum** there if this holds for every $$(x, y)$$ in some disc centred at $$(x_0, y_0)$$. Minima are defined with the inequality reversed. Maxima and minima together are **extrema**.

A local maximum only has to beat its neighbours; a global maximum has to beat everything.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 8.2 (Necessary Condition for an Extremum)</span>
If $$f$$ has a local extremum at an interior point $$(x_0, y_0)$$ where its partial derivatives exist, then

$$
f_x(x_0, y_0) = 0 \quad\text{and}\quad f_y(x_0, y_0) = 0.
$$

If the surface tilted in any direction, you could move that way to go higher (or lower).

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
The one-variable function $$g(t) = f(x_0 + t, y_0)$$ has a local extremum at $$t = 0$$, so $$g'(0) = f_x(x_0, y_0) = 0$$. The same argument with $$y$$ gives $$f_y(x_0, y_0) = 0$$.
</details>
</div>

<div class="definition-box" markdown="1">
<span class="box-title">Definition 8.3 (Critical Point and Saddle Point)</span>
A **critical point** of $$f$$ is a point where $$\nabla f = \mathbf{0}$$, or where a partial derivative fails to exist. A critical point that is not a local extremum is a **saddle point**.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: the converse fails</span>
Theorem 8.2 does not say every critical point is an extremum. The function $$f(x, y) = x^2 - y^2$$ has $$\nabla f = \mathbf{0}$$ at the origin, but it increases along the $$x$$-axis and decreases along the $$y$$-axis: the origin is a saddle, shaped like a mountain pass.
</div>

## 3. The second-derivative test

<div class="definition-box" markdown="1">
<span class="box-title">Definition 8.4 (Hessian Matrix)</span>
The **Hessian** of $$f$$ is the matrix of its second partial derivatives,

$$
H = \begin{pmatrix} f_{xx} & f_{xy} \\ f_{xy} & f_{yy} \end{pmatrix},
$$

which is symmetric by Theorem 7.4. Its determinant is

$$
\begin{equation}
D = f_{xx}f_{yy} - f_{xy}^2.
\label{eq:discriminant}
\end{equation}
$$

</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 8.5 (Second-Derivative Test)</span>
Let $$(x_0, y_0)$$ be a critical point where the second partial derivatives of $$f$$ are continuous, and evaluate \eqref{eq:discriminant} there.

1. If $$D > 0$$ and $$f_{xx} > 0$$, the point is a local minimum.
2. If $$D > 0$$ and $$f_{xx} < 0$$, the point is a local maximum.
3. If $$D < 0$$, the point is a saddle point.
4. If $$D = 0$$, the test gives no information.

Close to a critical point the surface looks like a quadratic — a bowl, a dome or a saddle — and the sign of $$D$$ tells which.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
At a critical point the first-order terms vanish, so the second-order Taylor expansion gives

$$
f(x_0 + h, y_0 + k) - f(x_0, y_0) \approx \tfrac12\left(f_{xx}h^2 + 2f_{xy}hk + f_{yy}k^2\right).
$$

If $$f_{xx} \ne 0$$, completing the square turns the bracket into

$$
f_{xx}\left[\left(h + \frac{f_{xy}}{f_{xx}}k\right)^2 + \frac{D}{f_{xx}^2}k^2\right].
$$

When $$D > 0$$, the square bracket is positive for every small step $$(h, k) \ne (0, 0)$$, so $$f$$ moves in the direction of the sign of $$f_{xx}$$ whichever way we step. When $$D < 0$$, the bracket is positive for steps with $$k = 0$$ and negative for steps with $$h = -f_{xy}k/f_{xx}$$, so $$f$$ rises in some directions and falls in others. (The case $$f_{xx} = 0$$ forces $$D \le 0$$ and is handled similarly.)
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: when the test is silent</span>
The functions $$x^4 + y^4$$, $$-x^4 - y^4$$ and $$x^4 - y^4$$ all have $$D = 0$$ at the origin, yet the origin is a minimum, a maximum and a saddle respectively. When $$D = 0$$, look at the function directly.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: eigenvalues of the Hessian</span>
The conditions in Theorem 8.5 are statements about the eigenvalues of $$H$$: a minimum when both are positive, a maximum when both are negative, a saddle when they have opposite signs. Lesson 18 explains why, and the same idea classifies equilibria of differential equations in Lessons 19 and 28.
</div>

## 4. Worked examples

<div class="example-box" markdown="1">
<span class="box-title">Example 8.6</span>
The function $$f(x, y) = x^3 - 3xy + y^3$$ has two critical points: a saddle point at $$(0, 0)$$ and a local minimum at $$(1, 1)$$.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
$$f_x = 3x^2 - 3y$$ and $$f_y = 3y^2 - 3x$$. Setting both to zero gives $$y = x^2$$ and $$x = y^2$$, so $$x = x^4$$, giving $$x = 0$$ or $$x = 1$$, and the critical points $$(0, 0)$$ and $$(1, 1)$$.

The second derivatives are $$f_{xx} = 6x$$, $$f_{yy} = 6y$$ and $$f_{xy} = -3$$, so $$D = 36xy - 9$$. At $$(0, 0)$$, $$D = -9 < 0$$: a saddle. At $$(1, 1)$$, $$D = 27 > 0$$ and $$f_{xx} = 6 > 0$$: a local minimum, with $$f(1, 1) = -1$$.
</details>
</div>

<div class="figure-with-text">
  <img src="{{ site.baseurl }}/images/lessons/08-critical-points-fig1.svg" alt="Contour plot of x cubed minus three x y plus y cubed, showing contour lines crossing at a saddle point at the origin and closed loops around a minimum at one, one">
  <div class="figure-explanation">
    <p>
      The <span style="color:#648fff;">blue curves</span> are level curves of \(f(x, y) = x^3 - 3xy + y^3\). The thicker curve is the level \(f = 0\).
    </p>
    <p>
      At the <span style="color:#dc267f;">pink cross</span>, the saddle point at the origin, the level curve \(f = 0\) crosses itself. Around the <span style="color:#fe6100;">orange dot</span>, the minimum at \((1, 1)\), the level curves form closed loops.
    </p>
  </div>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 8.7 (Least-Squares Estimate of a Growth Rate)</span>
An exponentially growing population satisfies $$\ln N = \ln N_0 + rt$$, a straight line in $$t$$. Suppose measurements of $$y = \ln N$$ on four days are

| $$t$$ (days) | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| $$y = \ln N$$ | 1.0 | 1.6 | 2.1 | 2.8 |

To fit a line $$y = a + bt$$, minimise the sum of squared errors $$S(a, b) = \sum_{i}(y_i - a - bt_i)^2$$. Setting $$S_a = S_b = 0$$ gives

$$
b = \frac{\sum_i(t_i - \bar{t})(y_i - \bar{y})}{\sum_i(t_i - \bar{t})^2} = 0.59,
\qquad
a = \bar{y} - b\bar{t} = 0.99,
$$

where bars denote averages. The growth rate is therefore $$r \approx 0.59$$ per day.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
$$S_a = -2\sum(y_i - a - bt_i) = 0$$ gives $$a = \bar{y} - b\bar{t}$$. Substituting into $$S_b = -2\sum t_i(y_i - a - bt_i) = 0$$ and simplifying gives the formula for $$b$$.

With $$\bar{t} = 1.5$$ and $$\bar{y} = 1.875$$: the deviations $$t_i - \bar{t}$$ are $$-1.5, -0.5, 0.5, 1.5$$ and $$y_i - \bar{y}$$ are $$-0.875, -0.275, 0.225, 0.925$$. Their products sum to $$2.95$$ and $$\sum(t_i - \bar{t})^2 = 5$$, so $$b = 0.59$$ and $$a = 1.875 - 0.885 = 0.99$$.
</details>

<details class="dropdown-box" markdown="1">
<summary>Why is this a minimum?</summary>
With $$n = 4$$ data points, $$S_{aa} = 2n > 0$$, $$S_{bb} = 2\sum t_i^2$$ and $$S_{ab} = 2\sum t_i$$, so

$$
\begin{aligned}
D &= 4n\sum t_i^2 - 4\left(\sum t_i\right)^2 \\
&= 4n\sum(t_i - \bar{t})^2 > 0.
\end{aligned}
$$

By Theorem 8.5 the critical point is a local minimum; since $$S$$ is a quadratic bowl, it is also the global minimum.
</details>
</div>

<details class="dropdown-box" markdown="1">
<summary>Python: check the fit with numpy</summary>

```python
import numpy as np

t = np.array([0, 1, 2, 3])
y = np.array([1.0, 1.6, 2.1, 2.8])
b, a = np.polyfit(t, y, 1)
print(f"slope r = {b:.2f}, intercept = {a:.2f}")
```

`numpy.polyfit` returns the slope $$0.59$$ and intercept $$0.99$$ found in Example 8.7.
</details>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: optimising under a constraint</span>
Sometimes the inputs are tied together — a fixed total dose split between two drugs, or a fixed budget. At the best point the level curve of $$f$$ just touches the constraint curve $$g = 0$$, so their gradients are parallel: $$\nabla f = \lambda\nabla g$$ for some number $$\lambda$$. This is the method of **Lagrange multipliers**. It is not needed later in this course.
</div>

## 5. Exercises

<div class="example-box" markdown="1">
<span class="box-title">Exercise 8.8</span>
Find and classify the critical points of $$f(x, y) = x^2 + xy + y^2 - 3x$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$f_x = 2x + y - 3 = 0$$ and $$f_y = x + 2y = 0$$ give the single critical point $$(2, -1)$$. There $$f_{xx} = 2$$, $$f_{yy} = 2$$, $$f_{xy} = 1$$, so $$D = 3 > 0$$ with $$f_{xx} > 0$$: a local minimum, which is also global because $$f$$ is a quadratic bowl.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 8.9</span>
Find and classify the critical points of $$f(x, y) = xy\,e^{-(x^2 + y^2)/2}$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$f_x = y(1 - x^2)e^{-(x^2 + y^2)/2}$$ and $$f_y = x(1 - y^2)e^{-(x^2 + y^2)/2}$$. Both vanish at $$(0, 0)$$ and at the four points $$(\pm1, \pm1)$$.

At the origin $$f_{xx} = f_{yy} = 0$$ and $$f_{xy} = 1$$, so $$D = -1$$: a saddle. At $$(1, 1)$$ and $$(-1, -1)$$, $$f = e^{-1} > 0$$ and these are local maxima; at $$(1, -1)$$ and $$(-1, 1)$$, $$f = -e^{-1}$$ and these are local minima (both have $$D = 4e^{-2} > 0$$).
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 8.10</span>
Show that $$f(x, y) = x^4 + y^4$$ has a minimum at the origin, even though Theorem 8.5 is inconclusive there.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
All second partial derivatives vanish at the origin, so $$D = 0$$. But $$f(x, y) \ge 0 = f(0, 0)$$ for every $$(x, y)$$, so the origin is a global minimum.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: what comes next</span>
Lesson 9 turns from differentiation to integration over regions of the plane and of space.
</div>
