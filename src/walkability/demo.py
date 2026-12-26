"""A small invented city, so the method runs without downloading anything."""
import geopandas as gpd
import numpy as np
from shapely.geometry import LineString, Point, box

CRS = "EPSG:9377"   # MAGNA-SIRGAS / Origen-Nacional, in metres


def city(seed=7, blocks=24, size=100):
    """Return segments, districts, thefts and crashes."""
    rng = np.random.default_rng(seed)
    x0, y0, side = 4_880_000, 2_070_000, blocks * size
    lines = []
    for i in range(blocks + 1):
        for j in range(blocks):
            a, b = i * size, j * size
            cut = rng.uniform(0.3, 1.0) * size
            lines += [LineString([(x0 + a, y0 + b), (x0 + a, y0 + b + cut)]),
                      LineString([(x0 + b, y0 + a), (x0 + b + cut, y0 + a)])]
    half = side / 2
    districts = gpd.GeoDataFrame(
        {"district": ["A", "B", "C", "D"], "population": [30_000, 12_000, 4_000, 18_000]},
        geometry=[box(x0 + dx, y0 + dy, x0 + dx + half, y0 + dy + half)
                  for dx, dy in [(0, 0), (half, 0), (0, half), (half, half)]], crs=CRS)

    def around(centre, n, spread):
        xy = np.clip(rng.normal(centre, spread, (n, 2)), 0, side)
        return [Point(x0 + x, y0 + y) for x, y in xy]

    # Thefts and crashes concentrate in different places, as in real life.
    thefts = around((1700, 1800), 500, 280) + around((500, 700), 200, 250)
    crashes = around((1800, 500), 120, 300) + around((600, 1900), 60, 200)
    return (gpd.GeoDataFrame(geometry=lines, crs=CRS), districts,
            gpd.GeoDataFrame(geometry=thefts, crs=CRS), gpd.GeoDataFrame(geometry=crashes, crs=CRS))
