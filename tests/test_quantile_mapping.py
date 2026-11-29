import numpy as np
import pytest

from quantile_mapping import aridity_index, quantile_map


def test_ratio_and_invalid_pet() -> None:
    np.testing.assert_allclose(aridity_index([0, 300], [100, 600]), [0, 0.5])
    with pytest.raises(ValueError, match="positive PET"):
        aridity_index([100], [0])


def test_quantile_mapping_and_tails() -> None:
    np.testing.assert_allclose(quantile_map([0, 1, 2], [2, 4, 6], [-1, 0.5, 3]), [2, 3, 6])
    np.testing.assert_allclose(quantile_map([0, 0, 1], [2, 4, 6], [0]), [3])


def test_degenerate_calibration_is_rejected() -> None:
    with pytest.raises(ValueError, match="must vary"):
        quantile_map([1, 1], [2, 3], [1])
