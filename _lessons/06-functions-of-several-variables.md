---
title: "Functions of Several Variables"
collection: lessons
permalink: /lessons/functions-of-several-variables/
chapter: "02. Multivariable Calculus"
chapter_order: 2
lesson_order: 1
excerpt: "Surfaces, level curves, and polar, cylindrical and spherical coordinates."
---

## 1. Motivation

The growth rate of a bacterial population depends on the population's size *and* on the concentration of drug around it. The concentration of a drug in tissue depends on three spatial coordinates and on time. Few quantities in biology depend on a single input.

This chapter extends calculus to functions of several variables. This lesson sets up the functions themselves: how to describe them, how to picture them, and which coordinate systems make them simplest.

## 2. Functions, domains and graphs

<div class="definition-box" markdown="1">
<span class="box-title">Definition 6.1 (Function of Several Variables)</span>
A **function of $$n$$ variables** is a rule $$f : \Omega \to \mathbb{R}$$ that assigns a single real number to each point of a set $$\Omega \subseteq \mathbb{R}^n$$, called the **domain**. We write $$f(x, y)$$ for $$n = 2$$, $$f(x, y, z)$$ for $$n = 3$$, and $$f(x_1, \ldots, x_n)$$ in general.

The inputs can vary independently; the output is always one number.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 6.2</span>
The domain of $$f(x, y) = \ln(1 - x^2 - y^2)$$ is the open unit disc $$x^2 + y^2 < 1$$. The domain of $$g(x, y) = \sqrt{y - x^2}$$ is the region on or above the parabola $$y = x^2$$.

<details class="dropdown-box" markdown="1">
<summary>Show reasoning</summary>
A logarithm needs a positive argument, so $$1 - x^2 - y^2 > 0$$. A square root needs a non-negative argument, so $$y - x^2 \ge 0$$.
</details>
</div>

A function of one variable is pictured as a curve $$y = f(x)$$. A function of two variables is pictured as a surface.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 6.3 (Graph, Level Curves and Traces)</span>
For $$f(x, y)$$:

- the **graph** is the surface $$z = f(x, y)$$ in three dimensions;
- a **level curve** is a set $$\{(x, y) : f(x, y) = c\}$$ in the $$xy$$-plane, for a constant $$c$$;
- a **trace** is the curve where the graph meets a plane, such as $$y = c$$ or $$x = c$$.

Level curves are the contour lines of a map: they show the height of the surface without drawing it in 3D.
</div>

![Surface plot of a bell-shaped concentration peak beside the matching contour plot of concentric circles]({{ site.baseurl }}/images/lessons/06-functions-of-several-variables-fig1.svg)

The figure shows a drug concentration $$c(x, y) = e^{-(x^2 + y^2)}$$ peaking at the origin. On the left is its graph; on the right are its level curves $$c = 0.2, 0.4, 0.6, 0.8$$, drawn in blue. The level curves are circles, and they crowd together where the surface is steep.

<div class="example-box" markdown="1">
<span class="box-title">Example 6.4</span>
The level curves of $$f(x, y) = x^2 + 4y^2$$ are the ellipses $$x^2 + 4y^2 = c$$ for $$c > 0$$, with semi-axes $$\sqrt{c}$$ along $$x$$ and $$\sqrt{c}/2$$ along $$y$$. The traces in the planes $$x = 0$$ and $$y = 0$$ are the parabolas $$z = 4y^2$$ and $$z = x^2$$. Together these show the surface is a bowl with elliptical cross-sections — an **elliptic paraboloid**.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 6.5</span>
For $$f(x, y) = y^2$$, every trace in a plane $$x = c$$ is the same parabola $$z = y^2$$. The surface is that parabola slid along the $$x$$-axis: a gutter.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: three variables</span>
The graph of $$f(x, y, z)$$ would live in four dimensions and cannot be drawn. Instead we draw **level surfaces** $$f(x, y, z) = c$$. For a drug spreading out from a point in tissue, these are spheres around the point.
</div>

<details class="dropdown-box" markdown="1">
<summary>Python: drawing level curves</summary>

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 300)
y = np.linspace(-2, 2, 300)
X, Y = np.meshgrid(x, y)
F = X**2 + 4 * Y**2

cs = plt.contour(X, Y, F, levels=[1, 2, 4, 6], colors="#648fff")
plt.clabel(cs)
plt.gca().set_aspect("equal")
plt.show()
```

The contours are ellipses twice as wide as they are tall, as Example 6.4 predicts.
</details>

## 3. Polar coordinates

Circles and anything with rotational symmetry are awkward in $$(x, y)$$ but simple when a point is described by its distance and direction from the origin.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 6.6 (Polar Coordinates)</span>
A point in the plane has **polar coordinates** $$(r, \theta)$$, where $$r \ge 0$$ is its distance from the origin and $$\theta$$ is the anticlockwise angle from the positive $$x$$-axis. They are related to Cartesian coordinates by

$$
\begin{equation}
x = r\cos\theta, \quad y = r\sin\theta, \qquad r^2 = x^2 + y^2, \quad \tan\theta = \frac{y}{x}.
\label{eq:polar}
\end{equation}
$$

</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: choosing the angle</span>
Adding $$2\pi$$ to $$\theta$$ gives the same point, so $$\theta$$ is only defined up to multiples of $$2\pi$$. Also, $$\arctan(y/x)$$ always returns an angle between $$-\pi/2$$ and $$\pi/2$$, which is the wrong quadrant when $$x < 0$$. A quick sketch settles it; in code, use `numpy.arctan2(y, x)`.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 6.7</span>
The circle $$x^2 + y^2 = a^2$$ is simply $$r = a$$. The circle $$x^2 + (y - 1)^2 = 1$$, of radius 1 centred at $$(0, 1)$$, is $$r = 2\sin\theta$$.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Expanding, $$x^2 + y^2 - 2y = 0$$. By \eqref{eq:polar} this is $$r^2 - 2r\sin\theta = 0$$, so $$r = 2\sin\theta$$ (or $$r = 0$$, the origin, which already lies on that curve).
</details>
</div>

## 4. Cylindrical and spherical coordinates

<div class="definition-box" markdown="1">
<span class="box-title">Definition 6.8 (Cylindrical Coordinates)</span>
**Cylindrical coordinates** $$(r, \theta, z)$$ use polar coordinates in the $$xy$$-plane and keep the height $$z$$:

$$
x = r\cos\theta, \quad y = r\sin\theta, \quad z = z.
$$

They suit tubes, such as blood vessels or airways, where $$r$$ is the distance from the central axis.
</div>

<div class="definition-box" markdown="1">
<span class="box-title">Definition 6.9 (Spherical Coordinates)</span>
**Spherical coordinates** $$(\rho, \theta, \phi)$$ describe a point by its distance $$\rho \ge 0$$ from the origin, the azimuthal angle $$\theta \in [0, 2\pi)$$ measured in the $$xy$$-plane from the positive $$x$$-axis, and the polar angle $$\phi \in [0, \pi]$$ measured down from the positive $$z$$-axis:

$$
\begin{equation}
x = \rho\sin\phi\cos\theta, \quad y = \rho\sin\phi\sin\theta, \quad z = \rho\cos\phi.
\label{eq:spherical}
\end{equation}
$$

Think of longitude ($$\theta$$), the angle down from the north pole ($$\phi$$), and the distance from the centre of the Earth ($$\rho$$).

<details class="dropdown-box" markdown="1">
<summary>Show derivation</summary>
The segment from the origin to the point has length $$\rho$$ and makes angle $$\phi$$ with the $$z$$-axis, so its height is $$z = \rho\cos\phi$$ and its shadow on the $$xy$$-plane has length $$\rho\sin\phi$$. Applying polar coordinates to that shadow, with angle $$\theta$$, gives $$x$$ and $$y$$.
</details>
</div>

<div class="figure-with-text">
  <img src="{{ site.baseurl }}/images/lessons/06-functions-of-several-variables-fig2.svg" alt="Diagram of spherical coordinates showing the distance rho from the origin to a point P, the angle phi from the vertical axis and the angle theta in the horizontal plane">
  <div class="figure-explanation">
    <p>
      The <span style="color:#648fff;">blue segment</span> joins the origin to the point \(P\) and has length \(\rho\). The <span style="color:#fe6100;">orange arc</span> marks the angle \(\phi\) between that segment and the \(z\)-axis.
    </p>
    <p>
      The dashed lines drop \(P\) onto the \(xy\)-plane. The <span style="color:#dc267f;">pink arc</span> marks the angle \(\theta\) between the positive \(x\)-axis and that shadow.
    </p>
  </div>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: conventions</span>
Many physics texts swap the names $$\theta$$ and $$\phi$$, and some write $$r$$ for $$\rho$$. Check the convention before using a formula from another source. This course uses Definition 6.9 throughout.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 6.10</span>
The surface $$\rho = 2\sin\phi\sin\theta$$ is the sphere $$x^2 + (y - 1)^2 + z^2 = 1$$, of radius 1 centred at $$(0, 1, 0)$$.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
Multiply both sides by $$\rho$$: $$\rho^2 = 2\rho\sin\phi\sin\theta$$. By \eqref{eq:spherical}, $$\rho^2 = x^2 + y^2 + z^2$$ and $$\rho\sin\phi\sin\theta = y$$, so $$x^2 + y^2 + z^2 = 2y$$. Complete the square in $$y$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 6.11 (A Radially Symmetric Lesion)</span>
Model a roughly spherical lesion of radius $$R$$ in which the drug concentration depends only on the distance from the centre. In Cartesian coordinates the concentration is a function of $$\sqrt{x^2 + y^2 + z^2}$$, which makes every calculation messy. In spherical coordinates it is simply $$c(\rho)$$, a function of one variable on $$0 \le \rho \le R$$.

Lessons 9, 10, 21 and 49 build on this example, ending with a model of how far a drug penetrates into such a lesion.
</div>

## 5. Exercises

<div class="example-box" markdown="1">
<span class="box-title">Exercise 6.12</span>
Find the domain of $$f(x, y) = \sqrt{xy}$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
We need $$xy \ge 0$$: the first and third quadrants, including both axes.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 6.13</span>
Convert the point $$(1, 1, \sqrt{2})$$ to spherical coordinates.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$\rho = \sqrt{1 + 1 + 2} = 2$$. Then $$\cos\phi = z/\rho = \sqrt{2}/2$$, so $$\phi = \pi/4$$. The point $$(1, 1)$$ in the $$xy$$-plane lies at $$\theta = \pi/4$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 6.14</span>
Describe the level surfaces of $$f(x, y, z) = x^2 + y^2$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
For $$c > 0$$, $$x^2 + y^2 = c$$ is a cylinder of radius $$\sqrt{c}$$ around the $$z$$-axis (any $$z$$ is allowed). For $$c = 0$$ it is the $$z$$-axis itself, and for $$c < 0$$ it is empty. In cylindrical coordinates the level surfaces are simply $$r = \sqrt{c}$$.
</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: what comes next</span>
Lesson 7 asks how fast these functions change when one input moves and the others are held fixed.
</div>
