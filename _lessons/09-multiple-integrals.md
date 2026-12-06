---
title: "Multiple Integrals and the Jacobian"
collection: lessons
permalink: /lessons/multiple-integrals/
chapter: "02. Multivariable Calculus"
chapter_order: 2
lesson_order: 4
excerpt: "Double and triple integrals, change of variables, and polar and spherical coordinates."
---

## 1. Motivation

Suppose a drug has diffused into a spherical lesion, with concentration $$c$$ varying from point to point. How much drug is inside the lesion? What is its average concentration? What fraction of the lesion's volume sees too little drug to kill the bacteria living there?

Each question is an integral over a three-dimensional region. This lesson builds such integrals from Riemann sums, as in Lesson 4, and shows how choosing coordinates that match the shape of the region makes them easy to compute.

## 2. Double integrals

<div class="definition-box" markdown="1">
<span class="box-title">Definition 9.1 (Double Integral)</span>
Cover a region $$R$$ of the plane with a grid of small rectangles of area $$\Delta A$$, and choose a point $$(x_{ij}^*, y_{ij}^*)$$ in each rectangle inside $$R$$. The **double integral** of $$f$$ over $$R$$ is the limit of the Riemann sums as the grid is refined,

$$
\iint_R f(x, y)\,dA = \lim \sum_{i,j} f(x_{ij}^*, y_{ij}^*)\,\Delta A.
$$

For $$f \ge 0$$ it is the volume between the region $$R$$ and the surface $$z = f(x, y)$$. With $$f = 1$$ it is the area of $$R$$.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 9.2 (Fubini's Theorem)</span>
If $$f$$ is continuous on the rectangle $$R = [a, b] \times [c, d]$$, then

$$
\iint_R f(x, y)\,dA = \int_c^d\left(\int_a^b f(x, y)\,dx\right)dy = \int_a^b\left(\int_c^d f(x, y)\,dy\right)dx.
$$

Slice the solid, find the area of each slice, and add up the slices — in either direction.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
For $$f \ge 0$$, the slice of the solid at height $$y$$ has cross-sectional area $$A(y) = \int_a^b f(x, y)\,dx$$, with $$y$$ held fixed. A thin slab of thickness $$\Delta y$$ has volume about $$A(y)\,\Delta y$$, so the volume $$V(y)$$ up to height $$y$$ satisfies $$V'(y) = A(y)$$, and the total volume is $$\int_c^d A(y)\,dy$$ by Theorem 4.8. Slicing the other way gives the same volume.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 9.3</span>
Over $$R = [0, 2] \times [0, 1]$$,

$$
\iint_R xy^2\,dA = \int_0^2\int_0^1 xy^2\,dy\,dx = \int_0^2 \frac{x}{3}\,dx = \frac{2}{3}.
$$

Integrating in the other order, $$\int_0^1\int_0^2 xy^2\,dx\,dy = \int_0^1 2y^2\,dy = \tfrac23$$, as Theorem 9.2 promises.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 9.4 (Regions Between Curves)</span>
Let $$g_1, g_2$$ be continuous and let $$f$$ be continuous on the region

$$
\begin{aligned}
R = \{(x, y) :{} & a \le x \le b, \\
& g_1(x) \le y \le g_2(x)\}.
\end{aligned}
$$

Then

$$
\iint_R f\,dA = \int_a^b\int_{g_1(x)}^{g_2(x)} f(x, y)\,dy\,dx.
$$

Similarly, if $$R$$ lies between curves $$x = h_1(y)$$ and $$x = h_2(y)$$ for $$c \le y \le d$$, integrate first in $$x$$ between those curves. The inner limits trace the boundary of the region; the outer limits are constants.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 9.5 (Reversing the Order)</span>
The integral $$\displaystyle\int_0^1\int_x^1 e^{y^2}\,dy\,dx$$ cannot be done in the order written, because $$e^{y^2}$$ has no elementary antiderivative. Reversing the order gives

$$
\int_0^1\int_0^y e^{y^2}\,dx\,dy = \int_0^1 y\,e^{y^2}\,dy = \frac{e - 1}{2}.
$$

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
The region is the triangle $$0 \le x \le y \le 1$$, with corners $$(0, 0)$$, $$(0, 1)$$ and $$(1, 1)$$. Described the other way, $$y$$ runs from $$0$$ to $$1$$ and, for each $$y$$, $$x$$ runs from $$0$$ to $$y$$. The inner integral is $$\int_0^y e^{y^2}\,dx = y\,e^{y^2}$$, and the substitution $$u = y^2$$ (Theorem 5.1) finishes it.
</details>
</div>

## 3. Changing variables

Substitution (Theorem 5.1) replaces $$dx$$ with $$g'(u)\,du$$. In two dimensions the stretching factor is a determinant.

<div class="definition-box" markdown="1">
<span class="box-title">Definition 9.6 (Jacobian)</span>
For a change of variables $$x = x(u, v)$$, $$y = y(u, v)$$, the **Jacobian** is

$$
\frac{\partial(x, y)}{\partial(u, v)} = \det\begin{pmatrix} \dfrac{\partial x}{\partial u} & \dfrac{\partial x}{\partial v} \\[2mm] \dfrac{\partial y}{\partial u} & \dfrac{\partial y}{\partial v} \end{pmatrix} = \frac{\partial x}{\partial u}\frac{\partial y}{\partial v} - \frac{\partial x}{\partial v}\frac{\partial y}{\partial u}.
$$

</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 9.7 (Change of Variables)</span>
If the change of variables maps a region $$S$$ of the $$uv$$-plane one-to-one onto a region $$R$$ of the $$xy$$-plane, and its Jacobian does not vanish on $$S$$, then

$$
\begin{equation}
\iint_R f(x, y)\,dA_{xy} = \iint_S f(x(u, v), y(u, v))\left\lvert\frac{\partial(x, y)}{\partial(u, v)}\right\rvert\,dA_{uv}.
\label{eq:change-of-variables}
\end{equation}
$$

The absolute value of the Jacobian is the factor by which the map stretches small areas.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
A small rectangle with sides $$\Delta u$$ and $$\Delta v$$ in the $$uv$$-plane is mapped to a small curved patch in the $$xy$$-plane. By the tangent plane approximation (Definition 7.10), the patch is approximately the parallelogram spanned by the vectors $$\left(x_u, y_u\right)\Delta u$$ and $$\left(x_v, y_v\right)\Delta v$$. A parallelogram's area is the absolute value of the determinant of its two side vectors, here $$\lvert\partial(x, y)/\partial(u, v)\rvert\,\Delta u\,\Delta v$$. Summing over all patches and refining the grid gives \eqref{eq:change-of-variables}.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 9.8 (Polar Coordinates)</span>
For $$x = r\cos\theta$$, $$y = r\sin\theta$$,

$$
\frac{\partial(x, y)}{\partial(r, \theta)} = \det\begin{pmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{pmatrix} = r\cos^2\theta + r\sin^2\theta = r,
$$

so in polar coordinates $$dA = r\,dr\,d\theta$$.
</div>

<div class="figure-with-text">
  <img src="{{ site.baseurl }}/images/lessons/09-multiple-integrals-fig1.svg" alt="Quarter of a polar grid with one highlighted cell whose curved outer side has length r times delta theta">
  <div class="figure-explanation">
    <p>
      The grey lines form a polar grid: circles of constant \(r\) and rays of constant \(\theta\). The <span style="color:#648fff;">blue cell</span> lies between radii \(r\) and \(r + \Delta r\) and between angles \(\theta\) and \(\theta + \Delta\theta\).
    </p>
    <p>
      Its <span style="color:#fe6100;">orange side</span> is an arc of length about \(r\,\Delta\theta\), so the cell's area is about \(r\,\Delta r\,\Delta\theta\). Cells of the same \(\Delta r\) and \(\Delta\theta\) grow larger away from the origin, which is why the factor \(r\) appears.
    </p>
  </div>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 9.9 (The Gaussian Integral)</span>

$$
\begin{equation}
\int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt{\pi}.
\label{eq:gaussian-integral}
\end{equation}
$$

There is no antiderivative to use, but squaring the integral turns it into a double integral that polar coordinates make easy.

<details class="dropdown-box" markdown="1">
<summary>Show derivation</summary>
Let $$I$$ be the integral. Then

$$
I^2 = \int_{-\infty}^{\infty}e^{-x^2}\,dx\int_{-\infty}^{\infty}e^{-y^2}\,dy = \iint_{\mathbb{R}^2} e^{-(x^2 + y^2)}\,dA = \int_0^{2\pi}\int_0^{\infty} e^{-r^2}\,r\,dr\,d\theta.
$$

The inner integral is $$\left[-\tfrac12 e^{-r^2}\right]_0^{\infty} = \tfrac12$$, so $$I^2 = 2\pi\cdot\tfrac12 = \pi$$ and $$I = \sqrt{\pi}$$, since $$I > 0$$.
</details>

The result \eqref{eq:gaussian-integral} fixes the constant in the solution of the diffusion equation in Lesson 22.
</div>

## 4. Triple integrals

<div class="definition-box" markdown="1">
<span class="box-title">Definition 9.10 (Triple Integral)</span>
For a function $$f(x, y, z)$$ on a solid region $$G$$, the **triple integral** $$\displaystyle\iiint_G f\,dV$$ is the limit of Riemann sums $$\sum f(x^*, y^*, z^*)\,\Delta V$$ over a grid of small boxes. It is evaluated as an iterated integral, as in Theorems 9.2 and 9.4, and $$\iiint_G 1\,dV$$ is the volume of $$G$$.

If $$f$$ is a density, such as a concentration, the triple integral is the total amount.
</div>

<div class="theorem-box" markdown="1">
<span class="box-title">Theorem 9.11 (Cylindrical and Spherical Volume Elements)</span>
In cylindrical and spherical coordinates (Definitions 6.8 and 6.9),

$$
\begin{equation}
dV = r\,dr\,d\theta\,dz
\qquad\text{and}\qquad
dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta.
\label{eq:spherical-volume}
\end{equation}
$$

A small spherical box has edges $$\Delta\rho$$ (outwards), $$\rho\,\Delta\phi$$ (along a line of longitude) and $$\rho\sin\phi\,\Delta\theta$$ (around a circle of latitude of radius $$\rho\sin\phi$$); their product gives the volume.

<details class="dropdown-box" markdown="1">
<summary>Sketch proof</summary>
The edge-length argument above is the geometric proof. The same factors come from the three-dimensional version of Theorem 9.7, whose Jacobian is a $$3 \times 3$$ determinant; computing it for the formulas of Definition 6.9 gives $$\rho^2\sin\phi$$ up to sign, which is a good exercise in linear algebra.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 9.12</span>
The volume of a ball of radius $$R$$ is

$$
\int_0^{2\pi}\int_0^{\pi}\int_0^R \rho^2\sin\phi\,d\rho\,d\phi\,d\theta = 2\pi\cdot 2\cdot\frac{R^3}{3} = \frac{4}{3}\pi R^3.
$$

The three integrals separate: $$\int_0^{2\pi}d\theta = 2\pi$$, $$\int_0^{\pi}\sin\phi\,d\phi = 2$$ and $$\int_0^R\rho^2\,d\rho = R^3/3$$.
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: radially symmetric functions</span>
If $$f$$ depends only on $$\rho$$, the two angular integrals always give $$2\pi\cdot 2 = 4\pi$$, so

$$
\iiint_{\rho \le R} f\,dV = \int_0^R f(\rho)\,4\pi\rho^2\,d\rho.
$$

This adds up thin spherical shells, each of area $$4\pi\rho^2$$ and thickness $$d\rho$$.
</div>

<div class="definition-box" markdown="1">
<span class="box-title">Definition 9.13 (Average Value)</span>
The **average value** of $$f$$ over a solid $$G$$ is

$$
\bar{f} = \frac{1}{\operatorname{vol}(G)}\iiint_G f\,dV,
$$

the three-dimensional version of Definition 4.4.
</div>

<div class="example-box" markdown="1">
<span class="box-title">Example 9.14 (Drug in a Spherical Lesion)</span>
Suppose the drug concentration in a lesion of radius $$R$$ is $$c(\rho) = c_0\rho^2/R^2$$: zero at the centre and $$c_0$$ at the surface. Then

- the total amount of drug is $$\dfrac{4\pi c_0R^3}{5}$$;
- the average concentration is $$\dfrac{3}{5}c_0$$;
- the fraction of the lesion's volume where $$c$$ is below a threshold $$m < c_0$$ is $$\left(\dfrac{m}{c_0}\right)^{3/2}$$.

If $$m = c_0/4$$ is the lowest concentration that kills the bacteria, one-eighth of the lesion is under-dosed, even though the average concentration, $$0.6c_0$$, is well above $$m$$. Averages can hide the regions that matter.

<details class="dropdown-box" markdown="1">
<summary>Show step-by-step</summary>
By the Remark above, the total is

$$
\begin{aligned}
&\int_0^R \frac{c_0\rho^2}{R^2}\,4\pi\rho^2\,d\rho \\
&\quad = \frac{4\pi c_0}{R^2}\cdot\frac{R^5}{5} = \frac{4\pi c_0R^3}{5}.
\end{aligned}
$$


Dividing by the volume $$\tfrac43\pi R^3$$ (Example 9.12) gives the average $$\tfrac35 c_0$$.

The concentration is below $$m$$ exactly when $$\rho < R\sqrt{m/c_0}$$, a smaller ball. Its volume divided by $$\tfrac43\pi R^3$$ is $$\left(\sqrt{m/c_0}\right)^3 = (m/c_0)^{3/2}$$. With $$m/c_0 = 1/4$$ this is $$1/8$$.
</details>

Lesson 49 derives the concentration profile in a lesion from a diffusion model rather than assuming it.
</div>

<details class="dropdown-box" markdown="1">
<summary>Python: check the total amount with scipy</summary>

```python
import numpy as np
from scipy.integrate import tplquad

c0, R = 1.0, 1.0

def integrand(rho, phi, theta):
    return c0 * rho**2 / R**2 * rho**2 * np.sin(phi)

total, _ = tplquad(integrand, 0, 2 * np.pi, 0, np.pi, 0, R)
print(total, 4 * np.pi * c0 * R**3 / 5)
```

The integrand includes the volume element $$\rho^2\sin\phi$$ from Theorem 9.11. Both numbers are $$2.513\ldots$$, matching Example 9.14.
</details>

## 5. Exercises

<div class="example-box" markdown="1">
<span class="box-title">Exercise 9.15</span>
Evaluate $$\displaystyle\iint_T xy\,dA$$, where $$T$$ is the triangle with corners $$(0, 0)$$, $$(1, 0)$$ and $$(1, 1)$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
For each $$x \in [0, 1]$$, $$y$$ runs from $$0$$ to $$x$$. So the integral is $$\int_0^1\int_0^x xy\,dy\,dx = \int_0^1 \dfrac{x^3}{2}\,dx = \dfrac{1}{8}$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 9.16</span>
Use polar coordinates to find the area of a disc of radius $$a$$.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
$$\displaystyle\int_0^{2\pi}\int_0^a r\,dr\,d\theta = 2\pi\cdot\frac{a^2}{2} = \pi a^2$$.
</details>
</div>

<div class="example-box" markdown="1">
<span class="box-title">Exercise 9.17</span>
A ball of radius $$R$$ has density $$\mu(\rho) = \mu_0\left(1 - \rho/R\right)$$, highest at the centre and zero at the surface. Find its mass.

<details class="dropdown-box" markdown="1">
<summary>Show solution</summary>
The mass is

$$
\begin{aligned}
&\int_0^R \mu_0\left(1 - \frac{\rho}{R}\right)4\pi\rho^2\,d\rho \\
&\quad = 4\pi\mu_0\left(\frac{R^3}{3} - \frac{R^3}{4}\right) \\
&\quad = \frac{\pi\mu_0R^3}{3}.
\end{aligned}
$$

</details>
</div>

<div class="remark-box" markdown="1">
<span class="box-title">Remark: what comes next</span>
Lesson 10 adds direction: the flow of material across surfaces. Combined with the integrals of this lesson, it turns conservation of mass into partial differential equations.
</div>
