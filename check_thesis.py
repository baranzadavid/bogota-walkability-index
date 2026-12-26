"""Check version 1 with the figures published in the thesis (tables 2 and 5)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

UPZ = pd.DataFrame({
    "upz": ["Galerías", "Teusaquillo", "P. Simón Bolívar", "La Esmeralda", "Quinta Paredes", "Salitre Oriental"],
    "people_per_ha": [141.6, 122.8, 7.2, 185.9, 138.8, 129.2],
    "thefts_per_ha": [2.08, 1.80, 0.06, 3.36, 2.76, 2.50],
    "index_v1": [0.0761, 0.0998, 0.3770, 0.0030, 0.0278, 0.0658],
})


def main():
    theft = UPZ["people_per_ha"].corr(UPZ["thefts_per_ha"])
    index = UPZ["people_per_ha"].corr(UPZ["index_v1"])
    print(f"Population density vs theft density: r = {theft:.2f}")
    print(f"Population density vs index:         r = {index:.2f}  (n = 6 districts)")
    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    ax.scatter(UPZ["people_per_ha"], UPZ["index_v1"], s=70, color="#d1495b")
    offsets = {"Galerías": (6, 6), "Teusaquillo": (-8, 9), "Quinta Paredes": (4, -15),
               "Salitre Oriental": (-92, -13), "La Esmeralda": (-35, 10)}
    for row in UPZ.itertuples():
        ax.annotate(row.upz, (row.people_per_ha, row.index_v1), fontsize=9,
                    xytext=offsets.get(row.upz, (8, -3)), textcoords="offset points")
    ax.set(xlabel="Population density (people per hectare)", ylabel="Median index, version 1",
           title="Version 1 mostly follows population density", ylim=(-0.03, 0.42), xlim=(0, 205))
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    plt.savefig(Path(__file__).parent / "docs" / "v1_check.png", dpi=150)
    return theft, index


if __name__ == "__main__":
    main()
