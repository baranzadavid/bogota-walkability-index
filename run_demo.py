"""Compare both versions on the invented city: python run_demo.py"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
from walkability import demo, index, spatial  # noqa: E402


def main():
    segments, districts, thefts, crashes = demo.city()
    supply = index.min_max(segments.length)

    theft_1 = spatial.allocated_density(segments, districts, len(thefts))
    crash_1 = spatial.allocated_density(segments, districts, len(crashes))
    theft_2 = spatial.observed_density(segments, thefts)
    crash_2 = spatial.observed_density(segments, crashes)
    segments["v1"] = index.walkability(supply, index.min_max(theft_1), index.min_max(crash_1))
    segments["v2"] = index.walkability(supply, index.min_max(theft_2), index.min_max(crash_2))

    corr = [np.corrcoef(a, b)[0, 1] for a, b in ((theft_1, crash_1), (theft_2, crash_2))]
    print(f"Theft vs crash correlation | v1: {corr[0]:.2f} | v2: {corr[1]:.2f}")
    print(f"Rank agreement between versions: {segments['v1'].corr(segments['v2'], method='spearman'):.2f}")
    for name in ("v1", "v2"):
        moran, p, labels = spatial.clusters(segments, name)
        print(f"{name}: Moran's I = {moran:.2f} (p = {p:.3f}), Low-Low segments: {labels.count('Low-Low')}")

    fig, axes = plt.subplots(1, 2, figsize=(10, 5.4))
    for ax, name, title in zip(axes, ("v1", "v2"),
                               ("Version 1: risk shared by population", "Version 2: risk where events happen")):
        segments.plot(name, ax=ax, cmap="viridis", vmin=0, vmax=1, linewidth=2)
        ax.set_title(title, fontsize=11)
        ax.set_axis_off()
    bar = fig.colorbar(plt.cm.ScalarMappable(cmap="viridis", norm=plt.Normalize(0, 1)), ax=axes,
                       orientation="horizontal", fraction=0.045, pad=0.03)
    bar.set_label("Walkability index (synthetic city)")
    plt.savefig(ROOT / "docs" / "demo_comparison.png", dpi=150, bbox_inches="tight")
    return corr


if __name__ == "__main__":
    main()
