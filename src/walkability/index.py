"""The index: IC = A * (1 - R) * (1 - S), each term scaled to 0-1."""
import numpy as np


def min_max(values, low=None, high=None):
    """Scale to 0-1 and clip. By default uses the 5th and 95th percentiles."""
    values = np.asarray(values, dtype=float)
    low = np.nanpercentile(values, 5) if low is None else low
    high = np.nanpercentile(values, 95) if high is None else high
    if high <= low:
        raise ValueError("The upper limit must be greater than the lower limit")
    return np.clip((values - low) / (high - low), 0, 1)


def walkability(supply, theft, crashes):
    """Multiply, not add: good pavements cannot make up for a dangerous street."""
    terms = [np.asarray(x, dtype=float) for x in (supply, theft, crashes)]
    if any(np.nanmin(x) < 0 or np.nanmax(x) > 1 for x in terms):
        raise ValueError("Scale every variable to 0-1 first")
    a, r, s = terms
    return a * (1 - r) * (1 - s)
