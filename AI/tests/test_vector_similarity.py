import numpy as np

from main.services.similarity import SimilarityService
from main.utils.vector import normalize


def test_normalize_returns_unit_vector() -> None:
    vector = np.array([3.0, 4.0])

    normalized = normalize(vector)

    assert np.allclose(normalized, np.array([0.6, 0.8]))
    assert np.isclose(np.linalg.norm(normalized), 1.0)


def test_normalize_keeps_zero_vector() -> None:
    vector = np.array([0.0, 0.0])

    assert np.array_equal(normalize(vector), vector)


def test_cosine_for_normalized_vectors() -> None:
    score = SimilarityService.cosine(
        np.array([1.0, 0.0]),
        np.array([0.5, 0.5]),
    )

    assert score == 0.5
