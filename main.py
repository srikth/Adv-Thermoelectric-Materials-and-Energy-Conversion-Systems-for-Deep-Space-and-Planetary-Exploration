
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# name: (temperatures K, zT)
MATERIALS = {
    "Bi2Te3":       ([300, 400, 500, 550],   [0.9, 1.0, 0.7, 0.5]),
    "PbTe/TAGS":    ([400, 600, 750, 800],   [0.6, 1.2, 1.5, 1.3]),
    "Skutterudite": ([400, 600, 800, 875],   [0.5, 0.9, 1.2, 1.1]),
    "Yb14MnSb11":   ([600, 900, 1200, 1275], [0.4, 0.9, 1.2, 1.1]),
    "SiGe":         ([500, 600, 800, 1000, 1275], [0.3, 0.4, 0.6, 0.75, 0.85]),
}
Q_HEAT = 4400.0        # W thermal (GPHS-RTG class)
HEAT_TO_TE = 0.90      # fraction of heat passing through the couples
DEVICE = 0.80          # losses from contacts, interfaces, etc.

def zT(name, T):
    x, y = MATERIALS[name]
    return np.where((T >= x[0]) & (T <= x[-1]), np.interp(T, x, y), 0.0)

def efficiency(z, Th, Tc):
    """Maximum efficiency for a constant average zT."""
    s = np.sqrt(1 + z)
    return (1 - Tc / Th) * (s - 1) / (s + Tc / Th)

def leg(Th, Tc, names, steps=400):
    """Cascade thin temperature slices, using the best listed material in each.
    One name = single-material leg. Ignores compatibility factor (upper bound)."""
    edges = np.linspace(Tc, Th, steps + 1)
    mid = 0.5 * (edges[1:] + edges[:-1])
    table = np.array([zT(n, mid) for n in names])
    if np.any(table.max(axis=0) == 0):
        return None, None               # temperature range not covered
    eta = 1 - np.prod(1 - efficiency(table.max(axis=0), edges[1:], edges[:-1]))
    return eta, [names[i] for i in table.argmax(axis=0)]

# environment: (hot side K, cold side K) - design assumptions
ENVIRONMENTS = {"Deep space": (1273, 575), "Mars surface": (850, 450),
                "Titan surface": (850, 350)}

if __name__ == "__main__":
    for env, (Th, Tc) in ENVIRONMENTS.items():
        print(f"\n{env}: {Th} K -> {Tc} K")
        options = {n: leg(Th, Tc, [n]) for n in MATERIALS}
        options["Segmented"] = leg(Th, Tc, list(MATERIALS))
        for name, (eta, used) in options.items():
            if eta is None:
                continue
            eta *= DEVICE
            extra = f"  [{' > '.join(dict.fromkeys(used[::-1]))}]" if name == "Segmented" else ""
            print(f"  {name:13s} eff={eta:6.1%}  P={eta*Q_HEAT*HEAT_TO_TE:5.0f} We{extra}")

    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.5))
    T = np.linspace(300, 1275, 600)
    for n in MATERIALS:
        a.plot(T, np.where(zT(n, T) > 0, zT(n, T), np.nan), label=n)
    a.set(xlabel="Temperature (K)", ylabel="zT", title="Materials")
    Th = np.linspace(700, 1270, 80)
    for Tc in (350, 450, 575):
        b.plot(Th, [leg(t, Tc, list(MATERIALS))[0] * DEVICE * 100 for t in Th],
               label=f"Cold side {Tc} K")
    b.set(xlabel="Hot side (K)", ylabel="Efficiency (%)", title="Segmented leg")
    for ax in (a, b):
        ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("thermoelectric_results.png", dpi=140)
