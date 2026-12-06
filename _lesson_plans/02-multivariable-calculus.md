# Detailed plans: Chapter 02. Multivariable Calculus (Lessons 06–10)

Format follows `LESSONS_GUIDE.md` section 11. Maths uses `$…$` for brevity; convert on
implementation. "(label)" marks an equation that gets a `\label`.

Front matter common to all five: `chapter: "02. Multivariable Calculus"`, `chapter_order: 2`.

Notation for the chapter: vectors bold ($\mathbf{x}$, $\mathbf{F}$); $\nabla$ for gradient;
spherical coordinates $(\rho, \theta, \phi)$ with $\phi$ measured from the positive $z$-axis
(state the convention in Lesson 06 and keep it to Lesson 49).

---

## Lesson 06 — Functions of Several Variables

- File `_lessons/06-functions-of-several-variables.md`, slug `functions-of-several-variables`, `lesson_order: 1`
- Excerpt: "Surfaces, level curves, and polar, cylindrical and spherical coordinates."
- Used later by: 07–10, 21 (radial diffusion), 49 (spherical lesion).

### 1. Motivation
A bacterial population's growth rate depends on its own size *and* on the drug
concentration; a drug concentration in tissue depends on three spatial coordinates and
time. Most quantities in biology depend on several inputs at once, so we need functions of
several variables and ways to picture them.

### 2. Functions, domains and graphs
- **Definition 6.1 (Function of several variables).** $f : \Omega \to \mathbb{R}$, $\Omega \subseteq \mathbb{R}^n$; notation $f(x, y)$, $f(x, y, z)$, $f(x_1, \ldots, x_n)$.
- **Example 6.2.** Domain of $f(x, y) = \ln(1 - x^2 - y^2)$ is the open unit disc; domain of $g(x, y) = \sqrt{y - x^2}$ is on or above the parabola $y = x^2$. Dropdown "Show reasoning".
- **Definition 6.3 (Graph, level curves and traces).** Graph $z = f(x, y)$ is a surface; a **level curve** is $\{(x, y) : f(x, y) = c\}$; a **trace** is the intersection of the surface with a plane such as $y = c$.
  Intuition: level curves are the contour lines of a map — height without the 3D picture.
- **Figure 1** (`06-functions-of-several-variables-fig1.svg`, standalone, two panels): left, surface plot of a concentration "blob" $c(x, y) = e^{-(x^2 + y^2)}$ (surface coloured with a single-hue blue colormap based on `#648fff`); right, level curves $c = 0.2, 0.4, 0.6, 0.8$ in blue `#648fff`, labelled with `clabel`. Alt: "Surface plot of a bell-shaped concentration peak and the matching contour plot of concentric circles".
- **Example 6.4.** Level curves of $f(x, y) = x^2 + 4y^2$ are ellipses with semi-axes $\sqrt{c}$ and $\sqrt{c}/2$; traces in $x = 0$ and $y = 0$ are parabolas. Sketch the surface (an elliptic paraboloid).
- **Example 6.5.** $f(x, y) = y^2$: every trace $x = c$ is the same parabola, so the surface is a gutter along the $x$-axis.
- **Remark: three variables.** For $f(x, y, z)$ we cannot draw the graph (it lives in 4D), but **level surfaces** $f = c$ can be drawn: for a drug spreading from a point, these are spheres.
- **Python dropdown** "Python: drawing level curves": `numpy.meshgrid` + `plt.contour` for Example 6.4; sentence: compare with the ellipses predicted.

### 3. Polar coordinates
- **Definition 6.6 (Polar coordinates).** $x = r\cos\theta$, $y = r\sin\theta$; $r^2 = x^2 + y^2$, $\tan\theta = y/x$ (label `eq:polar`).
- **Remark: choosing the angle.** $\theta$ is defined up to $2\pi$; $\arctan(y/x)$ returns the wrong quadrant for $x < 0$ (use a sketch, or `numpy.arctan2`).
- **Example 6.7.** The circle $x^2 + y^2 = a^2$ is $r = a$; the circle $x^2 + (y - 1)^2 = 1$ is $r = 2\sin\theta$. Dropdown: expand and substitute \eqref{eq:polar}.

### 4. Cylindrical and spherical coordinates
- **Definition 6.8 (Cylindrical coordinates).** $(r, \theta, z)$ with $x = r\cos\theta$, $y = r\sin\theta$, $z = z$. Natural for blood vessels and tubes.
- **Definition 6.9 (Spherical coordinates).** $\rho \ge 0$ distance from the origin, $\theta \in [0, 2\pi)$ azimuth, $\phi \in [0, \pi]$ angle from the positive $z$-axis:
  $x = \rho\sin\phi\cos\theta$, $y = \rho\sin\phi\sin\theta$, $z = \rho\cos\phi$ (label `eq:spherical`).
  Intuition: longitude ($\theta$), angle down from the north pole ($\phi$), and distance from the centre ($\rho$).
  Dropdown "Show derivation": project onto the $xy$-plane (length $\rho\sin\phi$), then use polar coordinates there.
- **Figure 2** (`06-functions-of-several-variables-fig2.svg`, figure-with-text): 3D axes in black, point $P$, segment $OP$ of length $\rho$ in blue `#648fff`, angle $\phi$ from the $z$-axis marked in orange `#fe6100`, angle $\theta$ in the $xy$-plane in pink `#dc267f`, projection dashed. Alt: "Diagram of spherical coordinates showing the distance rho from the origin, the angle phi from the vertical axis and the angle theta in the horizontal plane".
- **Remark: conventions.** Many physics texts swap $\theta$ and $\phi$; check before using a formula from elsewhere.
- **Example 6.10.** Identify $\rho = 2\sin\phi\sin\theta$: multiply by $\rho$, use \eqref{eq:spherical}, get $x^2 + (y-1)^2 + z^2 = 1$ — a sphere of radius 1 centred at $(0, 1, 0)$.
- **Example 6.11 (A radially symmetric lesion).** Model a spherical lesion of radius $R$ in which drug concentration depends only on distance from the centre, $c = c(\rho)$. In Cartesian form $c$ depends on $\sqrt{x^2 + y^2 + z^2}$, an awkward expression; in spherical coordinates it is a function of one variable. Forward pointer: Lessons 9, 10, 21 and 49 build on this.

### 5. Exercises
- **Exercise 6.12.** Domain of $f(x, y) = \sqrt{xy}$. Solution: first and third quadrants including the axes.
- **Exercise 6.13.** Convert $(1, 1, \sqrt{2})$ to spherical coordinates. Solution $\rho = 2$, $\theta = \pi/4$, $\phi = \pi/4$.
- **Exercise 6.14.** Describe the level surfaces of $f(x, y, z) = x^2 + y^2$. Solution: cylinders of radius $\sqrt{c}$ about the $z$-axis ($c > 0$), the $z$-axis for $c = 0$.

### Closing remark
"Lesson 7 asks how fast these functions change as one input moves at a time."

---

## Lesson 07 — Partial Derivatives and the Chain Rule

- File `_lessons/07-partial-derivatives.md`, slug `partial-derivatives`, `lesson_order: 2`
- Excerpt: "Partial derivatives, mixed partials, the multivariable chain rule and the gradient."
- Used later by: 08, 10, 14 (exactness test uses Theorem 7.4), 23, 28 (Jacobian).

### 1. Motivation
Take $f(N, D) = rN(1 - N/K) - \delta DN$, the growth rate of a population $N$ exposed to drug
$D$. "How much does raising the dose reduce growth, *at fixed population*?" is a derivative
in one variable with the other held still — a partial derivative.

### 2. Definition
- **Definition 7.1 (Partial derivatives).** $\frac{\partial f}{\partial x}(x_0, y_0) = \lim_{h\to0}\frac{f(x_0 + h, y_0) - f(x_0, y_0)}{h}$, similarly for $y$.
- **Remark: notation.** $f_x$, $\partial_x f$, $\frac{\partial f}{\partial x}$; the curly $\partial$ signals other variables are held fixed.
- **Interpretation box** (theorem-box titled `Interpretation`): $f_x(x_0, y_0)$ is the slope of the trace curve cut by the plane $y = y_0$.
- **Figure 1** (`07-partial-derivatives-fig1.svg`, figure-with-text): surface $z = 4 - x^2 - y^2/2$ in light grey; plane $y = 1$ translucent blue `#648fff`; trace curve orange `#fe6100`; tangent line at $x_0 = 1$ pink `#dc267f`. Alt: "Surface cut by a vertical plane, showing the trace curve and its tangent line whose slope is the partial derivative".
- **Example 7.2.** For $f(N, D)$ above, $f_N = r(1 - 2N/K) - \delta D$ and $f_D = -\delta N$. Interpretation: extra drug reduces growth more in larger populations.

### 3. Higher-order partial derivatives
- **Definition 7.3 (Second-order partial derivatives).** $f_{xx}, f_{yy}, f_{xy} = (f_x)_y, f_{yx} = (f_y)_x$ (state the order convention clearly; Leibniz form $\frac{\partial^2 f}{\partial y\,\partial x} = f_{xy}$).
- **Theorem 7.4 (Clairaut–Schwarz).** If $f_{xy}$ and $f_{yx}$ are continuous near a point, they are equal there.
  Intuition: the order in which you nudge $x$ and $y$ does not matter for smooth functions.
  Dropdown "Sketch proof": both mixed partials are limits of the same double difference $\frac{f(x+h, y+k) - f(x+h, y) - f(x, y+k) + f(x, y)}{hk}$, applying the mean value theorem in one variable then the other; continuity lets the limits agree. A full proof is an analysis exercise.
- **Example 7.5.** $f = x\sin y + e^{xy}$: compute all four second partials and confirm $f_{xy} = f_{yx} = \cos y + (1 + xy)e^{xy}$.

### 4. The chain rule
- **Theorem 7.6 (Chain rule along a path).** For $x = x(t)$, $y = y(t)$: $\frac{df}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$ (label `eq:chain-path`).
  Intuition: total change is the sum of the changes caused through each input.
  Dropdown "Sketch proof": $\Delta f \approx f_x\Delta x + f_y\Delta y$ for small steps (the tangent plane, Definition 7.10); divide by $\Delta t$.
- **Theorem 7.7 (Chain rule, two parameters).** For $x = x(s, t)$, $y = y(s, t)$: $f_s = f_x x_s + f_y y_s$, $f_t = f_x x_t + f_y y_t$.
- **Example 7.8 (A moving cell samples a concentration field).** A cell at $x(t)$ in a time-varying concentration $c(x, t)$ experiences $\frac{d}{dt}c(x(t), t) = c_t + c_x\,\dot{x}$. Forward pointer: with $\dot{x} = v$ this is the transport term of the advection equation (Lesson 23).
- **Example 7.9 (Implicit differentiation).** On a curve $F(x, y) = 0$, $\frac{dy}{dx} = -F_x/F_y$ (when $F_y \ne 0$). Apply to the curve $rN(1 - N/K) - \delta DN = 0$ to get $dN/dD$ along it. Forward pointer: nullclines in Lesson 28.

### 5. Gradient and linear approximation
- **Definition 7.10 (Tangent plane approximation).** $f(x_0 + h, y_0 + k) \approx f(x_0, y_0) + f_x h + f_y k$ (label `eq:tangent-plane`). Intuition: Definition 3.1 in two dimensions; the first-order part of a two-variable Taylor expansion.
- **Definition 7.11 (Gradient).** $\nabla f = (f_x, f_y)$, or $(f_x, f_y, f_z)$ in 3D.
- **Theorem 7.12 (Directional derivative).** The rate of change of $f$ in the direction of a unit vector $\mathbf{u}$ is $D_{\mathbf{u}}f = \nabla f\cdot\mathbf{u}$. Consequently $\nabla f$ points in the direction of steepest increase, with magnitude equal to that rate, and is perpendicular to level curves.
  Dropdown "Sketch proof": apply Theorem 7.6 to the path $(x_0 + tu_1, y_0 + tu_2)$; $\nabla f\cdot\mathbf{u} = \lVert\nabla f\rVert\cos\vartheta$ is largest at $\vartheta = 0$; along a level curve $df/dt = 0$, so $\nabla f$ is perpendicular to its tangent.
- **Example 7.13.** For $c(x, y) = e^{-(x^2 + y^2)}$ at $(1, 0)$: $\nabla c = (-2e^{-1}, 0)$ — concentration rises fastest towards the origin. Remark that diffusion moves material *down* the gradient (Lesson 10).
- **Remark: the Jacobian matrix.** Stacking the gradients of two functions $f, g$ gives the $2\times2$ matrix of partial derivatives used to linearise systems of ODEs in Lesson 28.
- **Python dropdown** "Python: check partial derivatives with finite differences": central differences (Example 3.12) for $f_N$, $f_D$ of Example 7.2 at given parameter values versus the formulas.

### 6. Exercises
- **Exercise 7.14.** All first and second partials of $f = x^3y^2 - 2xy$. Solution: $f_x = 3x^2y^2 - 2y$, $f_y = 2x^3y - 2x$, $f_{xx} = 6xy^2$, $f_{yy} = 2x^3$, $f_{xy} = f_{yx} = 6x^2y - 2$.
- **Exercise 7.15.** $z = x^2 + y^2$, $x = \cos t$, $y = 2\sin t$: find $dz/dt$ by Theorem 7.6 and directly. Solution $6\sin t\cos t$.
- **Exercise 7.16.** Direction of steepest increase of $f = xy^2$ at $(1, 2)$ and the rate. Solution $\nabla f = (4, 4)$, direction $(1, 1)/\sqrt{2}$, rate $4\sqrt{2}$.

### Closing remark
"Setting both partial derivatives to zero finds the peaks and passes of a surface — Lesson 8."

---

## Lesson 08 — Critical Points and the Hessian

- File `_lessons/08-critical-points.md`, slug `critical-points`, `lesson_order: 3`
- Excerpt: "Finding and classifying maxima, minima and saddle points of functions of two variables."
- Used later by: 18 (eigenvalues of the Hessian), 28, 32 (maximum sustainable yield), 46.

### 1. Motivation
Fitting a model to data means choosing parameters that minimise the mismatch; choosing a
harvesting effort means maximising yield. Both are optimisation of a function of several
variables. In one variable we set $f' = 0$ and check $f''$; here the second-derivative
check becomes richer because a point can be a maximum in one direction and a minimum in
another.

### 2. Extrema
- **Definition 8.1 (Local and global extrema).** Global max/min over $\Omega$; local max/min if the inequality holds on some disc around the point.
- **Theorem 8.2 (Necessary condition).** At an interior local extremum where the partials exist, $f_x = f_y = 0$.
  Intuition: if the surface tilted in any direction you could climb higher. Dropdown "Sketch proof": $g(t) = f(x_0 + t, y_0)$ has a local extremum at $t = 0$, so $g'(0) = f_x = 0$; same for $y$.
- **Definition 8.3 (Critical point, saddle point).** $\nabla f = \mathbf{0}$ (or a partial does not exist); a critical point that is not an extremum is a **saddle point**. Example in a Remark: $x^2 - y^2$ at the origin.

### 3. The second-derivative test
- **Definition 8.4 (Hessian).** $H = \begin{pmatrix} f_{xx} & f_{xy} \\ f_{xy} & f_{yy} \end{pmatrix}$ (symmetric by Theorem 7.4), $D = \det H = f_{xx}f_{yy} - f_{xy}^2$ (label `eq:discriminant`).
- **Theorem 8.5 (Second-derivative test).** At a critical point with continuous second partials: $D > 0, f_{xx} > 0$ local min; $D > 0, f_{xx} < 0$ local max; $D < 0$ saddle; $D = 0$ inconclusive.
  Intuition: near a critical point the surface is a quadratic bowl, dome or saddle, and $D$ tells which.
  Dropdown "Sketch proof": second-order Taylor expansion $f(x_0 + h, y_0 + k) - f(x_0, y_0) \approx \tfrac12(f_{xx}h^2 + 2f_{xy}hk + f_{yy}k^2)$; completing the square gives $\tfrac{f_{xx}}{2}\left[(h + \tfrac{f_{xy}}{f_{xx}}k)^2 + \tfrac{D}{f_{xx}^2}k^2\right]$, whose sign is fixed when $D > 0$ and changes with direction when $D < 0$.
- **Remark: when $D = 0$.** $x^4 + y^4$ (min), $-x^4 - y^4$ (max) and $x^4 - y^4$ (saddle) all have $D = 0$ at the origin.
- **Remark: eigenvalues.** $D > 0$ with $f_{xx} > 0$ means both eigenvalues of $H$ are positive; Lesson 18 makes this precise.

### 4. Worked examples
- **Example 8.6.** $f = x^3 - 3xy + y^3$: critical points $(0, 0)$ (saddle, $D = -9$) and $(1, 1)$ (local min, $D = 27$, $f_{xx} = 6$). Dropdown "Show step-by-step": $y = x^2$, $x = y^2$ ⇒ $x^4 = x$.
- **Figure 1** (`08-critical-points-fig1.svg`, figure-with-text): contour plot of Example 8.6 on $[-1.5, 2]^2$, contours in blue `#648fff`; saddle marked with a pink `#dc267f` cross; minimum with an orange `#fe6100` dot. Explanation: contours cross at the saddle and form closed loops around the minimum. Alt: "Contour plot showing crossing contour lines at a saddle point at the origin and closed loops around a minimum at one, one".
- **Example 8.7 (Least-squares estimate of a growth rate).** Log-population data $(t_i, y_i)$: $(0, 1.0), (1, 1.6), (2, 2.1), (3, 2.8)$. Minimise $S(a, b) = \sum_i(y_i - a - bt_i)^2$. Setting $S_a = S_b = 0$ gives the normal equations; the solution is $b = \frac{\sum(t_i - \bar t)(y_i - \bar y)}{\sum(t_i - \bar t)^2} = 0.59$, $a = \bar y - b\bar t = 0.99$. Since $\ln N = \ln N_0 + rt$ for exponential growth, $r \approx 0.59$ per day. Theorem 8.5 confirms a minimum ($S_{aa} = 2n > 0$, $D = 4n\sum(t_i - \bar t)^2 > 0$).
  Dropdown "Show step-by-step" with all sums ($\bar t = 1.5$, $\bar y = 1.875$, $\sum(t - \bar t)(y - \bar y) = 2.95$, $\sum(t - \bar t)^2 = 5$).
- **Python dropdown** "Python: check with numpy": `numpy.polyfit(t, y, 1)` returns `[0.59, 0.99]`.
- **Remark: constrained problems.** Optimising subject to a constraint (fixed total dose, fixed budget) uses Lagrange multipliers: at the optimum $\nabla f = \lambda\nabla g$. Not needed later in the course; one sentence of geometric intuition (level curve tangent to the constraint).

### 5. Exercises
- **Exercise 8.8.** Classify the critical points of $f = x^2 + xy + y^2 - 3x$. Solution: $(2, -1)$, $D = 3 > 0$, $f_{xx} = 2 > 0$, local (and global) min.
- **Exercise 8.9.** Classify the critical points of $f = xye^{-(x^2 + y^2)/2}$. Solution: $(0, 0)$ saddle; $(1, 1)$, $(-1, -1)$ maxima; $(1, -1)$, $(-1, 1)$ minima.
- **Exercise 8.10.** Show $f = x^4 + y^4$ has a minimum at the origin although Theorem 8.5 is inconclusive. Solution: $D = 0$; but $f \ge 0 = f(0, 0)$.

### Closing remark
"Integrating over regions of the plane and of space comes next, in Lesson 9."

---

## Lesson 09 — Multiple Integrals and the Jacobian

- File `_lessons/09-multiple-integrals.md`, slug `multiple-integrals`, `lesson_order: 4`
- Excerpt: "Double and triple integrals, change of variables, and polar and spherical coordinates."
- Used later by: 10, 22 (Gaussian integral), 47, 49 (volume fraction below the MIC).

### 1. Motivation
How much drug is inside a spherical lesion, what is its average concentration, and what
fraction of the lesion's volume sees too little drug to kill bacteria? Each question is
an integral over a three-dimensional region, best done in coordinates matched to the shape.

### 2. Double integrals
- **Definition 9.1 (Double integral).** Riemann sums $\sum f(x_i^*, y_j^*)\Delta A$ over a grid on a region $R$; $\iint_R f\,dA$ is the limit. Geometric meaning: volume under the surface (for $f \ge 0$); $\iint_R 1\,dA$ is the area of $R$.
- **Theorem 9.2 (Fubini).** For continuous $f$ on $[a, b]\times[c, d]$: $\iint_R f\,dA = \int_c^d\int_a^b f\,dx\,dy = \int_a^b\int_c^d f\,dy\,dx$.
  Intuition: slice the volume, find each slice's area, add the slices — in either direction.
  Dropdown "Sketch proof": the slice at height $y$ has area $A(y) = \int_a^b f(x, y)\,dx$, so $dV/dy = A(y)$ and $V = \int_c^d A(y)\,dy$; slicing the other way gives the same volume.
- **Example 9.3.** $\iint_{[0,2]\times[0,1]} xy^2\,dA = 2/3$, both orders.
- **Theorem 9.4 (Non-rectangular regions).** For $R = \{a \le x \le b,\ g_1(x) \le y \le g_2(x)\}$: $\iint_R f\,dA = \int_a^b\int_{g_1(x)}^{g_2(x)} f\,dy\,dx$; analogous for $x$ between curves in $y$.
- **Example 9.5 (Reversing the order).** $\int_0^1\int_x^1 e^{y^2}\,dy\,dx$ cannot be done as written; over the triangle $0 \le x \le y \le 1$ reverse to $\int_0^1\int_0^y e^{y^2}\,dx\,dy = \int_0^1 ye^{y^2}\,dy = (e - 1)/2$. Dropdown with a description of the region (sketch of the triangle in words).

### 3. Changing variables
- **Definition 9.6 (Jacobian).** For $x = x(u, v)$, $y = y(u, v)$: $\frac{\partial(x, y)}{\partial(u, v)} = \det\begin{pmatrix} x_u & x_v \\ y_u & y_v \end{pmatrix}$.
- **Theorem 9.7 (Change of variables).** If the map is one-to-one from $S$ onto $R$ with non-vanishing Jacobian, $\iint_R f\,dA_{xy} = \iint_S f(x(u, v), y(u, v))\left\lvert\frac{\partial(x, y)}{\partial(u, v)}\right\rvert\,dA_{uv}$ (label `eq:change-of-variables`).
  Intuition: the Jacobian is the factor by which the map stretches small areas — Theorem 5.1 in two dimensions.
  Dropdown "Sketch proof": a small $\Delta u \times \Delta v$ rectangle maps approximately to the parallelogram spanned by $(x_u, y_u)\Delta u$ and $(x_v, y_v)\Delta v$, whose area is $\lvert\det\rvert\Delta u\Delta v$; sum and take the limit.
- **Example 9.8 (Polar coordinates).** $\frac{\partial(x, y)}{\partial(r, \theta)} = r$, so $dA = r\,dr\,d\theta$.
- **Figure 1** (`09-multiple-integrals-fig1.svg`, figure-with-text): polar grid; one cell between radii $r$, $r + \Delta r$ and angles $\theta$, $\theta + \Delta\theta$ filled blue `#648fff`; its arc length $r\Delta\theta$ labelled in orange `#fe6100`. Explanation: the cell's area is about $r\,\Delta r\,\Delta\theta$, so cells far from the origin are larger. Alt: "Polar grid with one highlighted cell whose curved side has length r times delta theta".
- **Example 9.9 (The Gaussian integral).** $I = \int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt{\pi}$: $I^2 = \iint_{\mathbb{R}^2} e^{-(x^2 + y^2)}\,dA = \int_0^{2\pi}\int_0^\infty e^{-r^2}r\,dr\,d\theta = \pi$ (label `eq:gaussian-integral`). Remark: this normalises the fundamental solution of the diffusion equation (Lesson 22).

### 4. Triple integrals
- **Definition 9.10 (Triple integral).** $\iiint_G f\,dV$ via Riemann sums; iterated integrals as in Fubini; $\iiint_G 1\,dV$ is volume.
- **Theorem 9.11 (Cylindrical and spherical coordinates).** $dV = r\,dr\,d\theta\,dz$ and $dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ (label `eq:spherical-volume`).
  Intuition: a small spherical box has sides $\Delta\rho$, $\rho\Delta\phi$ and $\rho\sin\phi\,\Delta\theta$.
  Dropdown "Sketch proof": the side-length argument above; the $3\times3$ Jacobian determinant gives the same factor (computing it is a linear-algebra exercise).
- **Example 9.12.** Volume of a ball of radius $R$: $\int_0^{2\pi}\int_0^\pi\int_0^R \rho^2\sin\phi\,d\rho\,d\phi\,d\theta = \tfrac43\pi R^3$.
- **Remark: radial functions.** If $f$ depends only on $\rho$, the angular integrals give $4\pi$, so $\iiint_{\text{ball}} f\,dV = \int_0^R f(\rho)\,4\pi\rho^2\,d\rho$: add up thin spherical shells of area $4\pi\rho^2$.
- **Definition 9.13 (Average value).** $\bar f = \frac{1}{\text{vol}(G)}\iiint_G f\,dV$.
- **Example 9.14 (Drug in a spherical lesion).** Suppose $c(\rho) = c_0\rho^2/R^2$ (zero at the centre, $c_0$ at the surface). Total drug $= \frac{4\pi c_0R^3}{5}$; average $= \frac{3}{5}c_0$; the fraction of the lesion's volume with $c$ below a threshold $m < c_0$ is $(m/c_0)^{3/2}$. Interpretation: with $m = 0.25c_0$ one-eighth of the lesion is under-dosed, even though the average is well above $m$. Dropdowns "Show step-by-step" for each. Forward pointer: Lesson 49 derives $c(\rho)$ from a diffusion model rather than assuming it.
- **Python dropdown** "Python: check with scipy": `scipy.integrate.tplquad` for the total drug in Example 9.14 with $c_0 = R = 1$; sentence: matches $4\pi/5 \approx 2.513$.

### 5. Exercises
- **Exercise 9.15.** $\iint_T xy\,dA$, $T$ the triangle with vertices $(0, 0), (1, 0), (1, 1)$. Solution $1/8$.
- **Exercise 9.16.** Area of a disc of radius $a$ using polar coordinates. Solution $\pi a^2$.
- **Exercise 9.17.** A ball of radius $R$ has density $\mu(\rho) = \mu_0(1 - \rho/R)$. Find its mass. Solution $\pi\mu_0R^3/3$.

### Closing remark
"Lesson 10 adds direction to the picture: fluxes of material across surfaces, which is what turns these integrals into conservation laws."

---

## Lesson 10 — Vector Calculus Essentials

- File `_lessons/10-vector-calculus.md`, slug `vector-calculus`, `lesson_order: 5`
- Excerpt: "Vector fields, divergence, the Laplacian and the divergence theorem."
- Used later by: 20 (conservation laws), 21, 24, 49. Bridge lesson into Chapter 05.

### 1. Motivation
A drug spreading through tissue moves from high to low concentration. To write an
equation for this we need (i) a vector describing the flow at each point, (ii) a measure
of how much flows out of a small region, and (iii) a way to add these up over a whole
region. These are the vector field, the divergence and the divergence theorem.

### 2. Vector fields and flux
- **Definition 10.1 (Vector field).** $\mathbf{F} : \Omega \subseteq \mathbb{R}^n \to \mathbb{R}^n$; e.g. velocity of blood, or the **flux** $\mathbf{J}$ (amount crossing unit area per unit time).
- **Example 10.2 (Fick's law as a vector field).** $\mathbf{J} = -D\nabla c$ for $c = e^{-(x^2 + y^2)}$ gives $\mathbf{J} = 2Dc\,(x, y)$, pointing directly away from the peak. Remark: Fick's law is an empirical law; it is justified from random walks in Lesson 22.
- **Figure 1** (`10-vector-calculus-fig1.svg`, figure-with-text): contours of $c$ in blue `#648fff`, arrows of $\mathbf{J}$ in orange `#fe6100` (`plt.quiver`). Explanation: arrows cross contours at right angles (Theorem 7.12) and point down the gradient. Alt: "Circular concentration contours with flux arrows pointing radially outward, perpendicular to the contours".
- **Python dropdown** "Python: plot a flux field": the code for Figure 1 (meshgrid, contour, quiver), no file writing.

### 3. Divergence and the Laplacian
- **Definition 10.3 (Divergence).** $\nabla\cdot\mathbf{F} = \partial_x F_1 + \partial_y F_2 + \partial_z F_3$.
- **Interpretation box:** $\nabla\cdot\mathbf{F}$ is the net outflow per unit volume from a tiny box around the point (positive: source; negative: sink). Dropdown "Show why": flux out of a cube of side $h$ through the two $x$-faces is $\approx [F_1(x + h) - F_1(x)]h^2 \approx \partial_x F_1\,h^3$; add the three directions.
- **Definition 10.4 (Laplacian).** $\nabla^2 f = \nabla\cdot\nabla f = f_{xx} + f_{yy} + f_{zz}$ (label `eq:laplacian`). Intuition: measures how far $f$ at a point sits below the average of $f$ nearby — the 3D version of the second difference in Example 3.12.
- **Theorem 10.5 (Laplacian of a radial function).** If $f = f(\rho)$ in 3D, $\nabla^2 f = \frac{1}{\rho^2}\frac{d}{d\rho}\left(\rho^2\frac{df}{d\rho}\right)$ (label `eq:radial-laplacian`); in 2D polar, $\nabla^2 f = \frac{1}{r}\frac{d}{dr}\left(r\frac{df}{dr}\right)$.
  Intuition: the $\rho^2$ accounts for spherical shells getting bigger with radius.
  Dropdown "Sketch proof": $\partial\rho/\partial x = x/\rho$ so $f_x = f'(\rho)x/\rho$; differentiate again and sum the three directions, using $x^2 + y^2 + z^2 = \rho^2$, to get $f'' + \frac{2}{\rho}f'$, which equals the stated form.
- **Example 10.6.** Find all radial solutions of $\nabla^2 c = 0$ for $\rho > 0$: $c = A + B/\rho$. Dropdown: $\rho^2c' = $ const. Interpretation: steady concentration around a point source falls off like $1/\rho$.

### 4. The divergence theorem
- **Definition 10.7 (Outward flux through a closed surface).** $\oiint_{\partial G}\mathbf{F}\cdot\mathbf{n}\,dS$; for a sphere of radius $R$ and a radial field $\mathbf{F} = F_\rho(\rho)\hat{\boldsymbol{\rho}}$ it is simply $4\pi R^2F_\rho(R)$. (Keep surface integrals at this level — no general parametrised surfaces.)
- **Theorem 10.8 (Divergence theorem).** $\iiint_G\nabla\cdot\mathbf{F}\,dV = \oiint_{\partial G}\mathbf{F}\cdot\mathbf{n}\,dS$ (label `eq:divergence-theorem`).
  Intuition: total outflow from the boundary equals the sum of all the little outflows inside.
  Dropdown "Sketch proof": chop $G$ into small cubes; each cube's outflow is $\nabla\cdot\mathbf{F}\,\Delta V$ (Interpretation above); flux through a shared face leaves one cube and enters its neighbour, so interior faces cancel and only the boundary remains.
- **Example 10.9.** Check Theorem 10.8 for $\mathbf{F} = (x, y, z)$ on a ball of radius $R$: $\nabla\cdot\mathbf{F} = 3$, volume integral $4\pi R^3$; on the sphere $\mathbf{F}\cdot\mathbf{n} = R$, flux $R\cdot4\pi R^2$. Equal.
- **Example 10.10 (Preview: the diffusion equation).** For any fixed region $G$, $\frac{d}{dt}\iiint_G c\,dV = -\oiint_{\partial G}\mathbf{J}\cdot\mathbf{n}\,dS = -\iiint_G\nabla\cdot\mathbf{J}\,dV$; since $G$ is arbitrary, $c_t = -\nabla\cdot\mathbf{J} = D\nabla^2c$. Lesson 20 does this carefully, with sources and sinks.
- **Remark: curl.** The other derivative of a vector field, the curl, is not needed in this course.

### 5. Exercises
- **Exercise 10.11.** $\nabla\cdot(xy, yz, zx)$. Solution $x + y + z$.
- **Exercise 10.12.** Show $e^x\sin y$ satisfies $\nabla^2 f = 0$ (it is **harmonic**).
- **Exercise 10.13.** Using Theorem 10.5, find radial solutions of $\nabla^2 c = k^2c$ of the form $c = u(\rho)/\rho$. Solution: $u'' = k^2u$, so $c = (A\sinh k\rho + B\cosh k\rho)/\rho$. Remark in the solution: this is the drug-penetration profile of Lesson 49.

### Closing remark
"With flux, divergence and the divergence theorem in hand, Chapter 05 derives the diffusion, advection and reaction–diffusion equations from conservation of mass."
