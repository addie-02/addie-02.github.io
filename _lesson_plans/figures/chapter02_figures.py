# Figures for Lessons 06-10.
# Run from the repository root: python _lesson_plans/figures/chapter02_figures.py
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
plt.rcParams.update({"font.size": 12})
out = "images/lessons/"
BLUE, PURPLE, PINK, ORANGE, YELLOW, BLACK = "#648fff", "#785ef0", "#dc267f", "#fe6100", "#ffb000", "#222831"
blues = LinearSegmentedColormap.from_list("blues", ["#e8eeff", BLUE, "#2a4fb8"])

def save(name):
    plt.savefig(out + name, format="svg", bbox_inches="tight"); plt.close()

# Lesson 06, fig 1: surface and contours of a concentration blob
x = y = np.linspace(-2, 2, 120); X, Y = np.meshgrid(x, y); Z = np.exp(-(X**2 + Y**2))
fig = plt.figure(figsize=(9, 3.8))
ax = fig.add_subplot(1, 2, 1, projection="3d")
ax.plot_surface(X, Y, Z, cmap=blues, linewidth=0, antialiased=True)
ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$y$"); ax.set_zlabel(r"$c$"); ax.view_init(28, -60)
ax2 = fig.add_subplot(1, 2, 2)
cs = ax2.contour(X, Y, Z, levels=[0.2, 0.4, 0.6, 0.8], colors=BLUE, linewidths=1.8)
ax2.clabel(cs, fontsize=10); ax2.set_aspect("equal"); ax2.set_xlabel(r"$x$"); ax2.set_ylabel(r"$y$")
save("06-functions-of-several-variables-fig1.svg")

# Lesson 06, fig 2: spherical coordinates
fig = plt.figure(figsize=(4.6, 4.6)); ax = fig.add_subplot(projection="3d")
for v in ([1.4, 0, 0], [0, 1.4, 0], [0, 0, 1.4]):
    ax.plot([0, v[0]], [0, v[1]], [0, v[2]], color=BLACK, lw=1.2)
ax.text(1.5, 0, 0, r"$x$"); ax.text(0, 1.5, 0, r"$y$"); ax.text(0, 0, 1.5, r"$z$")
rho, th, ph = 1.2, np.pi/3, np.pi/4
P = rho*np.array([np.sin(ph)*np.cos(th), np.sin(ph)*np.sin(th), np.cos(ph)])
ax.plot([0, P[0]], [0, P[1]], [0, P[2]], color=BLUE, lw=2.4)
ax.scatter(*P, color=BLACK, s=25); ax.text(P[0], P[1], P[2]+0.08, r"$P$")
ax.plot([0, P[0]], [0, P[1]], [0, 0], color=BLACK, lw=1, ls="--")
ax.plot([P[0], P[0]], [P[1], P[1]], [0, P[2]], color=BLACK, lw=1, ls="--")
s = np.linspace(0, ph, 30); r = 0.45
ax.plot(r*np.sin(s)*np.cos(th), r*np.sin(s)*np.sin(th), r*np.cos(s), color=ORANGE, lw=2.2)
s = np.linspace(0, th, 30); r = 0.4
ax.plot(r*np.cos(s), r*np.sin(s), 0*s, color=PINK, lw=2.2)
ax.set_axis_off(); ax.view_init(22, 25); ax.set_box_aspect((1, 1, 1))
ax.set_xlim(-0.2, 1.5); ax.set_ylim(-0.2, 1.5); ax.set_zlim(-0.1, 1.6)
save("06-functions-of-several-variables-fig2.svg")

# Lesson 07: surface cut by the plane y = 1, trace and tangent
x = np.linspace(-2, 2, 60); y = np.linspace(-2, 2, 60); X, Y = np.meshgrid(x, y)
f = lambda x, y: 4 - x**2 - y**2/2
fig = plt.figure(figsize=(5, 4.2)); ax = fig.add_subplot(projection="3d")
ax.plot_surface(X, Y, f(X, Y), color="#cfd3da", alpha=0.55, linewidth=0)
xp = np.linspace(-2, 2, 2); zp = np.linspace(-4, 4.5, 2); XP, ZP = np.meshgrid(xp, zp)
ax.plot_surface(XP, np.ones_like(XP), ZP, color=BLUE, alpha=0.25, linewidth=0)
xt = np.linspace(-2, 2, 100); ax.plot(xt, np.ones_like(xt), f(xt, 1), color=ORANGE, lw=2.6)
x0 = 1.0; xs = np.linspace(0.2, 1.8, 2)
ax.plot(xs, np.ones_like(xs), f(x0, 1) - 2*x0*(xs - x0), color=PINK, lw=2.6)
ax.scatter([x0], [1], [f(x0, 1)], color=BLACK, s=25)
ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$y$"); ax.set_zlabel(r"$z$"); ax.view_init(22, -70)
save("07-partial-derivatives-fig1.svg")

# Lesson 08: contours of x^3 - 3xy + y^3
x = y = np.linspace(-1.5, 2, 300); X, Y = np.meshgrid(x, y); Z = X**3 - 3*X*Y + Y**3
fig, ax = plt.subplots(figsize=(4.6, 4.2))
ax.contour(X, Y, Z, levels=np.linspace(-3, 4, 22), colors=BLUE, linewidths=1.1, linestyles="solid")
ax.contour(X, Y, Z, levels=[0], colors=BLUE, linewidths=2.0)
ax.plot(0, 0, marker="X", color=PINK, ms=11); ax.plot(1, 1, marker="o", color=ORANGE, ms=9)
ax.set_aspect("equal"); ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$y$")
ax.spines[["top", "right"]].set_visible(False)
save("08-critical-points-fig1.svg")

# Lesson 09: polar grid with one highlighted cell
fig, ax = plt.subplots(figsize=(4.4, 4.4))
th = np.linspace(0, np.pi/2, 200)
for r in np.arange(0.5, 3.01, 0.5):
    ax.plot(r*np.cos(th), r*np.sin(th), color="#b8bcc4", lw=1)
for t in np.linspace(0, np.pi/2, 7):
    ax.plot([0, 3*np.cos(t)], [0, 3*np.sin(t)], color="#b8bcc4", lw=1)
r1, r2, t1, t2 = 2.0, 2.5, np.pi/6, np.pi/3
tt = np.linspace(t1, t2, 50)
xs = np.concatenate([r1*np.cos(tt), r2*np.cos(tt[::-1])]); ys = np.concatenate([r1*np.sin(tt), r2*np.sin(tt[::-1])])
ax.fill(xs, ys, color=BLUE, alpha=0.6, lw=0)
ax.plot(r2*np.cos(tt), r2*np.sin(tt), color=ORANGE, lw=3)
ax.set_aspect("equal"); ax.set_axis_off()
save("09-multiple-integrals-fig1.svg")

# Lesson 10: concentration contours and Fick flux arrows
x = y = np.linspace(-2, 2, 200); X, Y = np.meshgrid(x, y); C = np.exp(-(X**2 + Y**2))
xq = yq = np.linspace(-1.8, 1.8, 13); XQ, YQ = np.meshgrid(xq, yq); CQ = np.exp(-(XQ**2 + YQ**2))
D = 1.0; JX, JY = 2*D*CQ*XQ, 2*D*CQ*YQ
fig, ax = plt.subplots(figsize=(4.6, 4.4))
ax.contour(X, Y, C, levels=[0.1, 0.3, 0.5, 0.7, 0.9], colors=BLUE, linewidths=1.6)
ax.quiver(XQ, YQ, JX, JY, color=ORANGE, angles="xy", scale_units="xy", scale=1.6, width=0.006)
ax.set_aspect("equal"); ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$y$")
ax.spines[["top", "right"]].set_visible(False)
save("10-vector-calculus-fig1.svg")
