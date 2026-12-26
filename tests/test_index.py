import numpy as np
import pytest

from walkability import demo, index, spatial


def test_worked_example_from_the_thesis():
    assert index.walkability([0.90], [0.95], [0.10])[0] == pytest.approx(0.0405)


def test_scaling_is_clipped():
    assert index.min_max([0, 5, 20], 0, 10).tolist() == [0, 0.5, 1]


def test_unscaled_values_are_rejected():
    with pytest.raises(ValueError):
        index.walkability([0.5], [3.4], [0.1])


def test_sharing_by_population_makes_risks_identical():
    segments, districts, thefts, crashes = demo.city(blocks=10)
    a = spatial.allocated_density(segments, districts, 500)
    b = spatial.allocated_density(segments, districts, 60)
    assert np.allclose(index.min_max(a), index.min_max(b))


def test_observed_density_counts_nearby_events():
    segments, _, thefts, _ = demo.city()
    one = segments.iloc[[0]]
    expected = thefts.within(one.buffer(150).iloc[0]).sum() / (one.buffer(150).area.iloc[0] / 10_000)
    assert spatial.observed_density(segments, thefts).iloc[0] == pytest.approx(expected)
