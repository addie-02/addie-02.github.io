---
title: "Partial Derivatives and the Chain Rule"
collection: lessons
permalink: /lessons/partial-derivatives/
chapter: "02. Multivariable Calculus"
chapter_order: 2
lesson_order: 2
excerpt: "Partial derivatives, mixed partials, the multivariable chain rule and the gradient."
---

## 1. Motivation

Suppose a bacterial population $$N$$ is exposed to a drug at concentration $$D$$, and grows at rate

$$
f(N, D) = rN\left(1 - \frac{N}{K}\right) - \delta DN,
$$

logistic growth minus killing by the drug. A natural question is: how much does raising the dose reduce growth, *for a population of fixed size*? That is a derivative with respect to $$D$$ while $$N$$ is held still — a partial derivative.

## 2. Partial derivatives

<div class="definition-box" markdown="1">
<span class="box-title">Definition 7.1 (Partial Derivatives)</span>
Let $$f$$ be a function of two variables and $$(x_0, y_0)$$ a point of its domain. The **partial derivatives** of $$f$$ at $$(x_0, y_0)$$ are

$$
\frac{\partial f}{\partial x}(x_0, y_0) = \lim_{h \to 0}\frac{f(x_0 + h, y_0) - f(x_0, y_0)}{h},
\qquad
\frac{\partial f}{\partial y}(x_0, y_0) = \lim_{h \to 0}\frac{f(x_0, y_0 + h) - f(x_0, y_0)}{h},
$$

when these limits exist. To find $$\partial f/\partial x$$, treat $$y$$ as a constant and differentiate with respect to $$x$$ as in Lesson 1 — and vice versa.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: notation</span>
Common notations are $$\dfrac{\partial f}{\partial x}$$, $$f_x$$ and $$\partial_x f$$. The curly $$\partial$$ signals that the other variables are being held fixed. Partial derivatives are themselves functions of $$(x, y)$$.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Interpretation</span>
The plane $$y = y_0$$ cuts the surface $$z = f(x, y)$$ in a curve, the trace $$z = f(x, y_0)$$. The partial derivative $$f_x(x_0, y_0)$$ is the slope of that curve at $$x_0$$. Likewise $$f_y$$ is the slope of the trace cut by a plane $$x = x_0$$. Partial derivatives are slopes in the directions of the coordinate axes.
</div>

<div class="figure-with-text">
  <img src="{{ site.baseurl }}/images/lessons/07-partial-derivatives-fig1.svg" alt="Surface cut by a vertical plane, showing the trace curve where they meet and the tangent line to that curve, whose slope is the partial derivative">
  <div class="figure-explanation">
    <p>
      The grey surface is \(z = 4 - x^2 - y^2/2\). The <span style="color:#648fff;">blue plane</span> \(y = 1\) cuts it along the <span style="color:#fe6100;">orange trace curve</span> \(z = 3.5 - x^2\).
    </p>
    <p>
      The <span style="color:#dc267f;">pink line</span> is tangent to the trace at \(x = 1\). Its slope, \(-2\), is the partial derivative \(f_x(1, 1)\).
    </p>
  </div>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 7.2</span>
For the growth rate $$f(N, D)$$ of Section 1,

$$
\frac{\partial f}{\partial N} = r\left(1 - \frac{2N}{K}\right) - \delta D,
\qquad
\frac{\partial f}{\partial D} = -\delta N.
$$

Since $$\partial f/\partial D = -\delta N$$, an extra unit of drug reduces the growth rate more in a larger population.
</div>

## 3. Higher-order partial derivatives

<div class="definition-box" markdown="1">
<span class="box-title">Definition 7.3 (Second-Order Partial Derivatives)</span>
Differentiating the partial derivatives again gives four **second-order partial derivatives**:

$$
f_{xx} = \frac{\partial^2 f}{\partial x^2}, \quad
f_{yy} = \frac{\partial^2 f}{\partial y^2}, \quad
f_{xy} = \frac{\partial}{\partial y}\left(\frac{\partial f}{\partial x}\right) = \frac{\partial^2 f}{\partial y\,\partial x}, \quad
f_{yx} = \frac{\partial}{\partial x}\left(\frac{\partial f}{\partial y}\right) = \frac{\partial^2 f}{\partial x\,\partial y}.
$$

The last two are the **mixed partial derivatives**. In subscript notation, differentiate in the order the subscripts are read, left to right.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 7.4 (Clairaut–Schwarz)</span>
If $$f_{xy}$$ and $$f_{yx}$$ are continuous near a point, then they are equal at that point:

$$
\frac{\partial^2 f}{\partial y\,\partial x} = \frac{\partial^2 f}{\partial x\,\partial y}.
$$

For smooth functions, the order in which you differentiate does not matter.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Both mixed derivatives can be written as limits of the same double difference,

$$
\frac{f(x + h, y + k) - f(x + h, y) - f(x, y + k) + f(x, y)}{hk},
$$

as $$h, k \to 0$$. Applying the mean value theorem first in $$x$$ and then in $$y$$ shows this quotient equals $$f_{xy}$$ at some nearby point; doing it in the other order gives $$f_{yx}$$ at another nearby point. Continuity makes both tend to the same limit. A full proof is an exercise in analysis.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 7.5</span>
For $$f(x, y) = x\sin y + e^{xy}$$,

$$
f_{xx} = y^2e^{xy}, \quad f_{yy} = -x\sin y + x^2e^{xy}, \quad f_{xy} = f_{yx} = \cos y + (1 + xy)e^{xy}.
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
First, $$f_x = \sin y + ye^{xy}$$ and $$f_y = x\cos y + xe^{xy}$$. Differentiating $$f_x$$ with respect to $$y$$ (product rule on $$ye^{xy}$$) gives $$\cos y + e^{xy} + xye^{xy}$$. Differentiating $$f_y$$ with respect to $$x$$ gives $$\cos y + e^{xy} + xye^{xy}$$ — the same, as Theorem 7.4 promises.
</details>
</div>

## 4. The chain rule

In a model, the inputs to a function often change in time themselves. The chain rule says how the output then changes.

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 7.6 (Chain Rule Along a Path)</span>
Let $$f(x, y)$$ have continuous partial derivatives, and let $$x = x(t)$$ and $$y = y(t)$$ be differentiable. Then

$$
\begin{equation}
\frac{d}{dt}f(x(t), y(t)) = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}.
\label{eq:chain-path}
\end{equation}
$$

The total rate of change is the sum of the changes passed on through each input.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Over a short time $$\Delta t$$ the inputs change by $$\Delta x$$ and $$\Delta y$$. By the tangent plane approximation (Definition 7.10 below), $$\Delta f \approx f_x\,\Delta x + f_y\,\Delta y$$, with an error much smaller than $$\lvert\Delta x\rvert + \lvert\Delta y\rvert$$. Divide by $$\Delta t$$ and let $$\Delta t \to 0$$.
</details>
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 7.7 (Chain Rule with Two Parameters)</span>
If $$x = x(s, t)$$ and $$y = y(s, t)$$, then

$$
\frac{\partial f}{\partial s} = \frac{\partial f}{\partial x}\frac{\partial x}{\partial s} + \frac{\partial f}{\partial y}\frac{\partial y}{\partial s},
\qquad
\frac{\partial f}{\partial t} = \frac{\partial f}{\partial x}\frac{\partial x}{\partial t} + \frac{\partial f}{\partial y}\frac{\partial y}{\partial t}.
$$

This is \eqref{eq:chain-path} applied once with $$t$$ fixed and once with $$s$$ fixed.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 7.8 (A Moving Cell Samples a Concentration Field)</span>
A cell moves along a line with position $$x(t)$$ through a chemical whose concentration $$c(x, t)$$ varies in space and time. The concentration the cell experiences changes at rate

$$
\frac{d}{dt}c(x(t), t) = \frac{\partial c}{\partial t} + \frac{\partial c}{\partial x}\frac{dx}{dt}.
$$

The first term is the change at a fixed place; the second is the change caused by moving into a region of different concentration. When the cell drifts with a flow of speed $$v$$, the second term is $$v\,\partial c/\partial x$$, which becomes the transport term of the advection equation in Lesson 23.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Apply Theorem 7.6 with inputs $$x(t)$$ and $$t$$ itself, noting $$dt/dt = 1$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 7.9 (Implicit Differentiation)</span>
On a curve defined by $$F(x, y) = 0$$, with $$y$$ a function of $$x$$ and $$F_y \ne 0$$,

$$
\frac{dy}{dx} = -\frac{F_x}{F_y}.
$$

For example, the drug-treated population of Section 1 has zero growth on the curve $$r\left(1 - \dfrac{N}{K}\right) - \delta D = 0$$ (dividing $$f = 0$$ by $$N \ne 0$$). Along it, $$\dfrac{dN}{dD} = -\dfrac{-\delta}{-r/K} = -\dfrac{\delta K}{r}$$: each extra unit of drug lowers the population that can be sustained by $$\delta K/r$$.

<details class="dropdown-box" markdown="1">
<summary>Show derivation</summary>
Differentiate $$F(x, y(x)) = 0$$ with respect to $$x$$ using \eqref{eq:chain-path} with $$t = x$$: $$F_x + F_y\,\dfrac{dy}{dx} = 0$$. Rearrange.
</details>

Curves like this, where one rate of change vanishes, are the nullclines of Lesson 28.
</div>

## 5. Linear approximation and the gradient

<div class="definition-box" markdown="1">
<span class="box-title">Definition 7.10 (Tangent Plane Approximation)</span>
Near $$(x_0, y_0)$$,

$$
\begin{equation}
f(x_0 + h, y_0 + k) \approx f(x_0, y_0) + f_x(x_0, y_0)\,h + f_y(x_0, y_0)\,k.
\label{eq:tangent-plane}
\end{equation}
$$

The right-hand side describes the tangent plane to the surface. It is the two-variable version of the linear approximation, Definition 3.1, and the first-order part of a two-variable Taylor expansion.
</div>

<div class="definition-box" markdown="1">
<span class="box-title">Definition 7.11 (Gradient)</span>
The **gradient** of $$f$$ is the vector of its partial derivatives,

$$
\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right) \quad\text{or}\quad \nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}\right)
$$

in two or three dimensions. With it, \eqref{eq:tangent-plane} reads $$f(\mathbf{x}_0 + \mathbf{h}) \approx f(\mathbf{x}_0) + \nabla f(\mathbf{x}_0)\cdot\mathbf{h}$$.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 7.12 (Directional Derivative)</span>
The rate of change of $$f$$ at a point, moving in the direction of a unit vector $$\mathbf{u}$$, is

$$
D_{\mathbf{u}}f = \nabla f\cdot\mathbf{u}.
$$

Consequently $$\nabla f$$ points in the direction in which $$f$$ increases fastest, its length $$\lVert\nabla f\rVert$$ is that fastest rate, and $$\nabla f$$ is perpendicular to the level curves of $$f$$.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Move along the straight path $$(x_0 + tu_1, y_0 + tu_2)$$. By \eqref{eq:chain-path}, $$\dfrac{df}{dt} = f_xu_1 + f_yu_2 = \nabla f\cdot\mathbf{u}$$. Writing this as $$\lVert\nabla f\rVert\cos\vartheta$$, where $$\vartheta$$ is the angle between $$\nabla f$$ and $$\mathbf{u}$$, shows it is largest when $$\vartheta = 0$$. Along a level curve $$f$$ does not change, so $$\nabla f\cdot\mathbf{u} = 0$$ for the tangent direction $$\mathbf{u}$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 7.13</span>
For the concentration $$c(x, y) = e^{-(x^2 + y^2)}$$ of Lesson 6, $$\nabla c = -2e^{-(x^2 + y^2)}(x, y)$$. At $$(1, 0)$$ this is $$(-2e^{-1}, 0)$$: concentration increases fastest towards the origin, at rate $$2e^{-1} \approx 0.74$$ per unit distance.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: towards the Jacobian matrix</span>
Diffusing substances move *down* the gradient, from high to low concentration; Lesson 10 turns this into Fick's law. And stacking the gradients of two functions $$f(x, y)$$ and $$g(x, y)$$ as rows gives the $$2 \times 2$$ matrix of partial derivatives used to linearise systems of differential equations in Lesson 28.
</div>

<details class="dropdown-box" markdown="1">
<summary>Python: check partial derivatives with finite differences</summary>

```python
r, K, delta = 1.0, 100.0, 0.05

def f(N, D):
    return r * N * (1 - N / K) - delta * D * N

N, D, h = 30.0, 4.0, 1e-5
fN_numeric = (f(N + h, D) - f(N - h, D)) / (2 * h)
fD_numeric = (f(N, D + h) - f(N, D - h)) / (2 * h)
print(fN_numeric, r * (1 - 2 * N / K) - delta * D)
print(fD_numeric, -delta * N)
```

The central differences of Example 3.12 agree with the formulas of Example 7.2: both give $$0.2$$ and $$-1.5$$.
</details>

## 6. Exercises

<div class="example-box" markdown="1">
<span class="box-title">Exercise 7.14</span>
Find all first and second partial derivatives of $$f(x, y) = x^3y^2 - 2xy$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$f_x = 3x^2y^2 - 2y$$, $$f_y = 2x^3y - 2x$$, $$f_{xx} = 6xy^2$$, $$f_{yy} = 2x^3$$, and $$f_{xy} = f_{yx} = 6x^2y - 2$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 7.15</span>
Let $$z = x^2 + y^2$$ with $$x = \cos t$$ and $$y = 2\sin t$$. Find $$dz/dt$$ using Theorem 7.6, and check by substituting first.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
By Theorem 7.6,

$$
\begin{aligned}
\frac{dz}{dt} &= 2x(-\sin t) + 2y(2\cos t) \\
&= -2\sin t\cos t + 8\sin t\cos t \\
&= 6\sin t\cos t.
\end{aligned}
$$

Directly, $$z = \cos^2 t + 4\sin^2 t = 1 + 3\sin^2 t$$, so $$dz/dt = 6\sin t\cos t$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 7.16</span>
In which direction does $$f(x, y) = xy^2$$ increase fastest at $$(1, 2)$$, and at what rate?

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$\nabla f = (y^2, 2xy) = (4, 4)$$ at $$(1, 2)$$. By Theorem 7.12, the direction is $$(1, 1)/\sqrt{2}$$ and the rate is $$\lVert(4, 4)\rVert = 4\sqrt{2}$$.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: what comes next</span>
Setting both partial derivatives to zero locates the peaks, pits and passes of a surface. Lesson 8 finds and classifies them.
</div>
