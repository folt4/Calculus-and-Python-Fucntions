# Question 10 - Gradient descent for L(w) = w^4 - 4w^2 + 5
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def L(w):
    return w**4 - 4*w**2 + 5


def dL(w):
    return 4*w**3 - 8*w


def gradient_descent(w0, eta=0.05, steps=50):
    w = w0
    path = [w]
    for k in range(steps):
        w = w - eta * dL(w)
        path.append(w)
    return w, path


eta = 0.05
steps = 50
crit = math.sqrt(2)

print("Critical points from part (a): w = -sqrt(2), 0, +sqrt(2)")
print(f"sqrt(2) = {crit:.10f}")
print()

paths = {}
for w0 in [-0.5, 0.5]:
    final_w, path = gradient_descent(w0, eta, steps)
    paths[w0] = path
    print("Starting value =", w0)
    print("Final value =", final_w)
    print("Loss =", L(final_w))
    print("Distance from nearest critical min =", abs(abs(final_w) - crit))
    print()

# ---- Black and white plot ----
w = np.linspace(-2.2, 2.2, 400)
fig, ax = plt.subplots(figsize=(6.5, 4))
ax.plot(w, L(w), "k-", lw=1.8, label="L(w)")
markers = {-0.5: ("o", "start -0.5"), 0.5: ("s", "start 0.5")}
for w0, path in paths.items():
    p = np.array(path)
    m, lab = markers[w0]
    ax.plot(p, L(p), "k", ls="--" if w0 < 0 else ":", marker=m,
            markerfacecolor="white", markeredgecolor="k", ms=4, lw=1, label=lab)
ax.plot([-crit, crit], [1, 1], "k*", ms=12, label="minima (±√2, 1)")
ax.plot([0], [5], "kx", ms=10, mew=2, label="local max (0, 5)")
ax.set_xlabel("w"); ax.set_ylabel("L(w)")
ax.set_title("Gradient descent on L(w) = w^4 - 4w^2 + 5")
ax.grid(True, color="0.8", lw=0.5)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig("q10_gd_plot.png", dpi=200)
