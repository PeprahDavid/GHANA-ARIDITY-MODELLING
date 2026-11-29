"""Reconstructed empirical quantile mapping for a teaching example."""

import argparse
from pathlib import Path

import matplotlib
import numpy as np


def aridity_index(precipitation: np.ndarray, pet: np.ndarray) -> np.ndarray:
    """Divide precipitation by PET measured in matching units and periods."""
    precipitation = np.asarray(precipitation, dtype=float)
    pet = np.asarray(pet, dtype=float)
    if precipitation.shape != pet.shape:
        raise ValueError("Precipitation and PET must have matching shapes")
    if (not np.isfinite(precipitation).all() or not np.isfinite(pet).all()
            or np.any(precipitation < 0) or np.any(pet <= 0)):
        raise ValueError("Use finite nonnegative precipitation and positive PET")
    return precipitation / pet


def quantile_map(
    model_training: np.ndarray, station_training: np.ndarray, model_new: np.ndarray
) -> np.ndarray:
    """Map values using calibration distributions and clipped empirical tails."""
    source, reference, values = (
        np.asarray(sample, dtype=float) for sample in (model_training, station_training, model_new)
    )
    if any(sample.ndim != 1 or not np.isfinite(sample).all()
           for sample in (source, reference, values)):
        raise ValueError("Expected one-dimensional finite samples")
    if source.size < 2 or reference.size < 2:
        raise ValueError("Each calibration sample needs at least two values")
    unique, counts = np.unique(source, return_counts=True)
    if unique.size < 2:
        raise ValueError("Model calibration values must vary")
    # Give tied source values the mean plotting position of their ranks.
    midpoints = (np.cumsum(counts) - (counts + 1) / 2) / (source.size - 1)
    probabilities = np.interp(values, unique, midpoints)
    return np.quantile(reference, probabilities)


def demo(output: Path) -> None:
    """Generate a synthetic calibration/validation illustration."""
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    rng = np.random.default_rng(42)
    reference = aridity_index(rng.gamma(4, 140, 180), rng.uniform(800, 1400, 180))
    modeled = 0.78 * reference + 0.18 + rng.normal(0, 0.04, reference.size)
    split = 120
    corrected = quantile_map(modeled[:split], reference[:split], modeled[split:])
    fig, axis = plt.subplots(figsize=(6, 4.4), layout="constrained")
    for series, label in ((reference[split:], "Reference"), (modeled[split:], "Uncorrected"),
                          (corrected, "Quantile-mapped")):
        axis.step(np.sort(series), np.arange(1, series.size + 1) / series.size,
                  where="post", label=label)
    axis.set(title="Quantile mapping on synthetic held-out values",
             xlabel="Illustrative precipitation / PET", ylabel="Empirical cumulative probability")
    axis.legend(frameon=False)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("results/quantile-mapping.png"))
    demo(parser.parse_args().output)
