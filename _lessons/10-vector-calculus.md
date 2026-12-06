---
title: "Vector Calculus Essentials"
collection: lessons
permalink: /lessons/vector-calculus/
chapter: "02. Multivariable Calculus"
chapter_order: 2
lesson_order: 5
excerpt: "Vector fields, divergence, the Laplacian and the divergence theorem."
---

## 1. Motivation

A drug spreading through tissue moves from where it is concentrated to where it is scarce. To write an equation for this we need three things:

1. a vector at each point describing which way, and how fast, the drug is flowing;
2. a measure of how much flows out of a small region around each point;
3. a way to add these up over a whole region, such as a lesion.

These are the vector field, the divergence and the divergence theorem. Together with the Laplacian, they are the language of the partial differential equations in Chapter 05.

## 2. Vector fields and flux

<div class="definition-box" markdown="1">
<span class="box-title">Definition 10.1 (Vector Field)</span>
A **vector field** assigns a vector to each point of a region: $$\mathbf{F} : \Omega \subseteq \mathbb{R}^n \to \mathbb{R}^n$$, written $$\mathbf{F} = (F_1, F_2)$$ or $$(F_1, F_2, F_3)$$.

Examples are the velocity of blood at each point of a vessel, and the **flux** $$\mathbf{J}$$ of a substance: the amount crossing a unit area per unit time, pointing in the direction of flow.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 10.2 (Fick's Law)</span>
Diffusing molecules spread down concentration gradients. **Fick's law** states that the flux is proportional to minus the gradient,

$$
\mathbf{J} = -D\,\nabla c,
$$

where the constant $$D > 0$$ is the **diffusion coefficient**. For the concentration $$c(x, y) = e^{-(x^2 + y^2)}$$, Example 7.13 gives $$\nabla c = -2c\,(x, y)$$, so

$$
\mathbf{J} = 2Dc\,(x, y),
$$

which points directly away from the peak at the origin.
</div>

<div class="figure-with-text">
  <img src="{{ site.baseurl }}/images/lessons/10-vector-calculus-fig1.svg" alt="Circular concentration contours with flux arrows pointing radially outward, crossing the contours at right angles">
  <div class="figure-explanation">
    <p>
      The <span style="color:#648fff;">blue circles</span> are level curves of the concentration \(c(x, y) = e^{-(x^2 + y^2)}\). The <span style="color:#fe6100;">orange arrows</span> show the flux \(\mathbf{J} = -D\nabla c\).
    </p>
    <p>
      The arrows cross the level curves at right angles (Theorem 7.12) and point from high concentration to low. They are longest at a middle distance: near the peak the gradient is small, and far away there is little left to move.
    </p>
  </div>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: where Fick's law comes from</span>
Fick's law is an empirical law. Lesson 22 derives it from the random motion of individual molecules.
</div>

<details class="dropdown-box" markdown="1">
<summary>Python: plot a flux field</summary>

```python
import numpy as np
import matplotlib.pyplot as plt

D = 1.0
x = np.linspace(-2, 2, 200)
X, Y = np.meshgrid(x, x)
plt.contour(X, Y, np.exp(-(X**2 + Y**2)), levels=5, colors="#648fff")

xq = np.linspace(-1.8, 1.8, 13)
XQ, YQ = np.meshgrid(xq, xq)
C = np.exp(-(XQ**2 + YQ**2))
plt.quiver(XQ, YQ, 2 * D * C * XQ, 2 * D * C * YQ, color="#fe6100")
plt.gca().set_aspect("equal")
plt.show()
```

The arrows reproduce the outward flux of Example 10.2.
</details>

## 3. Divergence and the Laplacian

<div class="definition-box" markdown="1">
<span class="box-title">Definition 10.3 (Divergence)</span>
The **divergence** of a vector field $$\mathbf{F} = (F_1, F_2, F_3)$$ is the scalar function

$$
\nabla\cdot\mathbf{F} = \frac{\partial F_1}{\partial x} + \frac{\partial F_2}{\partial y} + \frac{\partial F_3}{\partial z},
$$

with the last term omitted in two dimensions.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Interpretation</span>
$$\nabla\cdot\mathbf{F}$$ at a point is the net outflow per unit volume from a tiny box around that point. Where it is positive, more leaves than arrives (a source); where it is negative, more arrives than leaves (a sink).

<details class="dropdown-box" markdown="1">
<summary>Show why</summary>
Take a small cube of side $$h$$. Through its two faces perpendicular to the $$x$$-axis, the net outflow is about $$\left[F_1(x + h, y, z) - F_1(x, y, z)\right]h^2 \approx \dfrac{\partial F_1}{\partial x}h^3$$. Adding the three directions gives $$(\nabla\cdot\mathbf{F})\,h^3$$; divide by the volume $$h^3$$.
</details>
</div>

<div class="definition-box" markdown="1">
<span class="box-title">Definition 10.4 (Laplacian)</span>
The **Laplacian** of a function $$f$$ is the divergence of its gradient,

$$
\begin{equation}
\nabla^2 f = \nabla\cdot\nabla f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}.
\label{eq:laplacian}
\end{equation}
$$

It measures how far $$f$$ at a point lies below the average of $$f$$ nearby — the three-dimensional version of the second difference in Example 3.12. Where $$\nabla^2 c > 0$$, a point is less concentrated than its surroundings and diffusion fills it in.
</div>

For radially symmetric functions, such as the lesion concentration of Example 6.11, the Laplacian reduces to an ordinary derivative in $$\rho$$.

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 10.5 (Laplacian of a Radial Function)</span>
If $$f$$ depends only on the distance $$\rho$$ from the origin in three dimensions, then

$$
\begin{equation}
\nabla^2 f = \frac{1}{\rho^2}\frac{d}{d\rho}\left(\rho^2\frac{df}{d\rho}\right) = \frac{d^2f}{d\rho^2} + \frac{2}{\rho}\frac{df}{d\rho}.
\label{eq:radial-laplacian}
\end{equation}
$$

In two dimensions, for $$f$$ depending only on $$r$$, $$\nabla^2 f = \dfrac{1}{r}\dfrac{d}{dr}\left(r\dfrac{df}{dr}\right)$$. The factor $$\rho^2$$ accounts for spherical shells growing larger with radius.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Since $$\rho = \sqrt{x^2 + y^2 + z^2}$$, $$\dfrac{\partial\rho}{\partial x} = \dfrac{x}{\rho}$$, and the chain rule gives $$\dfrac{\partial f}{\partial x} = f'(\rho)\dfrac{x}{\rho}$$. Differentiating again with the product rule,

$$
\frac{\partial^2 f}{\partial x^2} = f''(\rho)\frac{x^2}{\rho^2} + f'(\rho)\left(\frac{1}{\rho} - \frac{x^2}{\rho^3}\right).
$$

Adding the matching expressions for $$y$$ and $$z$$ and using $$x^2 + y^2 + z^2 = \rho^2$$ gives $$f'' + \dfrac{2}{\rho}f'$$, which expands the first form of \eqref{eq:radial-laplacian}.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 10.6</span>
The radially symmetric solutions of $$\nabla^2 c = 0$$ for $$\rho > 0$$ are

$$
c(\rho) = A + \frac{B}{\rho},
$$

for constants $$A$$ and $$B$$. The steady concentration around a small source that releases drug at a constant rate therefore falls off like $$1/\rho$$.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
By \eqref{eq:radial-laplacian}, $$\dfrac{d}{d\rho}\left(\rho^2 c'\right) = 0$$, so $$\rho^2 c' = -B$$ for a constant $$B$$. Then $$c' = -B/\rho^2$$ and integrating gives $$c = A + B/\rho$$.
</details>
</div>

## 4. The divergence theorem

<div class="definition-box" markdown="1">
<span class="box-title">Definition 10.7 (Outward Flux Through a Closed Surface)</span>
For a closed surface $$\partial G$$ bounding a solid $$G$$, with outward unit normal $$\mathbf{n}$$, the **outward flux** of $$\mathbf{F}$$ is

$$
\iint_{\partial G}\mathbf{F}\cdot\mathbf{n}\,dS,
$$

the total amount leaving $$G$$ through its surface per unit time. For a sphere of radius $$R$$ centred at the origin and a field pointing radially with strength $$F_\rho(\rho)$$, the normal is the radial direction and the flux is simply $$4\pi R^2F_\rho(R)$$: the sphere's area times the outward strength.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 10.8 (Divergence Theorem)</span>
For a solid $$G$$ with closed boundary surface $$\partial G$$ and a vector field $$\mathbf{F}$$ with continuous partial derivatives,

$$
\begin{equation}
\iiint_G \nabla\cdot\mathbf{F}\,dV = \iint_{\partial G}\mathbf{F}\cdot\mathbf{n}\,dS.
\label{eq:divergence-theorem}
\end{equation}
$$

The total outflow through the boundary equals the sum of all the small outflows inside.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
Chop $$G$$ into many small cubes. By the Interpretation above, the outflow from each cube is about $$(\nabla\cdot\mathbf{F})\,\Delta V$$, so the left-hand side of \eqref{eq:divergence-theorem} is the total outflow from all the cubes. But wherever two cubes share a face, what leaves one enters the other, so these contributions cancel in pairs. Only the faces on the boundary of $$G$$ are left, and their total outflow is the right-hand side. Making this exact for curved boundaries is done in a vector calculus course.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 10.9</span>
Check Theorem 10.8 for $$\mathbf{F} = (x, y, z)$$ on the ball of radius $$R$$. The divergence is $$1 + 1 + 1 = 3$$, so the left-hand side is $$3\cdot\tfrac43\pi R^3 = 4\pi R^3$$. On the sphere, $$\mathbf{F}$$ points radially with strength $$\rho = R$$, so by Definition 10.7 the flux is $$4\pi R^2\cdot R = 4\pi R^3$$. The two sides agree.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 10.10 (Preview: the Diffusion Equation)</span>
Let $$c$$ be the concentration of a diffusing substance, with no sources or sinks. For any fixed region $$G$$, the amount inside can change only by flow across the boundary:

$$
\frac{d}{dt}\iiint_G c\,dV = -\iint_{\partial G}\mathbf{J}\cdot\mathbf{n}\,dS = -\iiint_G \nabla\cdot\mathbf{J}\,dV,
$$

using \eqref{eq:divergence-theorem}. Because this holds for every region $$G$$, the integrands must agree, so $$\dfrac{\partial c}{\partial t} = -\nabla\cdot\mathbf{J}$$. Fick's law then gives

$$
\frac{\partial c}{\partial t} = D\,\nabla^2 c,
$$

the **diffusion equation**. Lesson 20 repeats this derivation carefully and adds production and decay.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: curl</span>
Vector calculus courses also study the curl, which measures rotation in a vector field. It is not needed in this course.
</div>

## 5. Exercises

<div class="example-box" markdown="1">
<span class="box-title">Exercise 10.11</span>
Compute $$\nabla\cdot\mathbf{F}$$ for $$\mathbf{F} = (xy, yz, zx)$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$\dfrac{\partial(xy)}{\partial x} + \dfrac{\partial(yz)}{\partial y} + \dfrac{\partial(zx)}{\partial z} = y + z + x$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 10.12</span>
Show that $$f(x, y) = e^x\sin y$$ satisfies $$\nabla^2 f = 0$$. (Functions with this property are called **harmonic**.)

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$f_{xx} = e^x\sin y$$ and $$f_{yy} = -e^x\sin y$$, so $$\nabla^2 f = f_{xx} + f_{yy} = 0$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 10.13</span>
Find the radially symmetric solutions of $$\nabla^2 c = k^2 c$$ in three dimensions, where $$k > 0$$, by writing $$c = u(\rho)/\rho$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
With $$c = u/\rho$$, $$\rho^2 c' = \rho u' - u$$, so $$\dfrac{d}{d\rho}\left(\rho^2c'\right) = \rho u''$$. By \eqref{eq:radial-laplacian}, $$\nabla^2 c = u''/\rho$$, and the equation becomes $$u'' = k^2u$$. Hence $$u = A\sinh(k\rho) + B\cosh(k\rho)$$ and

$$
c(\rho) = \frac{A\sinh(k\rho) + B\cosh(k\rho)}{\rho}.
$$

This equation describes a drug that diffuses while being taken up by cells at a rate proportional to its concentration; Lesson 49 uses this solution for drug penetration into a spherical lesion.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: what comes next</span>
With flux, divergence and the divergence theorem in hand, Chapter 05 derives the diffusion, advection and reaction–diffusion equations from conservation of mass. First, Chapters 03 and 04 develop the ordinary differential equations that those models build on.
</div>
