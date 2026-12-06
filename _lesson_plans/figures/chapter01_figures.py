# Figures for Lessons 03 and 04.
# Run from the repository root: python _lesson_plans/figures/chapter01_figures.py
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 12})
out = "images/lessons/"  # run from the repository root
# Lesson 03
x = np.linspace(-2, 2, 400)
fig, ax = plt.subplots(figsize=(5, 3.6))
ax.plot(x, np.exp(x), color="#222831", lw=2.4, label=r"$e^x$")
ax.plot(x, 1 + x, color="#648fff", lw=1.8, label=r"$T_1$")
ax.plot(x, 1 + x + x**2/2, color="#fe6100", lw=1.8, label=r"$T_2$")
ax.plot(x, 1 + x + x**2/2 + x**3/6, color="#dc267f", lw=1.8, label=r"$T_3$")
ax.set_ylim(-1, 7.5); ax.set_xlabel(r"$x$"); ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
plt.savefig(out + "03-taylor-series-fig1.svg", format="svg", bbox_inches="tight"); plt.close()
# Lesson 04
C0, k = 10, 0.5
t = np.linspace(0, 8, 400); n = 8; dt = 1.0
fig, ax = plt.subplots(figsize=(5, 3.6))
edges = np.arange(0, 8, dt)
ax.bar(edges, C0*np.exp(-k*(edges+dt)), width=dt, align="edge", color="#fe6100", alpha=0.35, edgecolor="#fe6100", lw=1.2)
ax.plot(t, C0*np.exp(-k*t), color="#648fff", lw=2.2)
ax.set_xlabel(r"time $t$"); ax.set_ylabel(r"$C(t)$"); ax.set_xlim(0, 8); ax.set_ylim(0, 10.5)
ax.spines[["top", "right"]].set_visible(False)
plt.savefig(out + "04-integration-fig1.svg", format="svg", bbox_inches="tight"); plt.close()
