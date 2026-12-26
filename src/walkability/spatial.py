"""Two ways to give each street segment a level of risk, and the cluster tests."""
import warnings

import geopandas as gpd
from esda.moran import Moran, Moran_Local
from libpysal.weights import KNN


def allocated_density(segments, districts, total):
    """Version 1: share a city total among districts by population.

    Every segment in a district gets the same value, and any two event types
    shared out this way are perfectly correlated.
    """
    d = districts.copy()
    d["density"] = total * d["population"] / d["population"].sum() / (d.area / 10_000)
    points = gpd.GeoDataFrame(geometry=segments.geometry.interpolate(0.5, normalized=True),
                              crs=segments.crs)
    joined = points.sjoin(d[["density", "geometry"]], how="left", predicate="intersects")
    return joined.groupby(level=0)["density"].first()


def observed_density(segments, events, radius=150):
    """Version 2: events per hectare around each segment, from their real location."""
    if segments.crs != events.crs or not segments.crs.is_projected:
        raise ValueError("Use the same projected CRS (metres) for both layers")
    zones = gpd.GeoDataFrame(geometry=segments.buffer(radius), crs=segments.crs)
    hits = events[["geometry"]].sjoin(zones, predicate="within")
    counts = hits["index_right"].value_counts().reindex(segments.index, fill_value=0)
    return counts / (zones.area / 10_000)


def clusters(segments, column, k=8, seed=42):
    """Return Moran's I, its p-value and a LISA label per segment."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        weights = KNN.from_dataframe(segments.set_geometry(segments.centroid), k=k)
        weights.transform = "r"
        moran = Moran(segments[column], weights, permutations=999)
        local = Moran_Local(segments[column], weights, permutations=999, seed=seed)
    names = {1: "High-High", 2: "Low-High", 3: "Low-Low", 4: "High-Low"}
    labels = [names[q] if p < 0.05 else "Not significant" for q, p in zip(local.q, local.p_sim)]
    return moran.I, moran.p_sim, labels
