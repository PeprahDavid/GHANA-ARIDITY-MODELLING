# Bias correction of NASA POWER data for aridity estimation in Ghana

**David Kofi Peprah — co-author | Published research portfolio**

## Research objective

Evaluate NASA POWER-derived estimates of aridity across Ghana and investigate whether calibration against ground-based meteorological observations improves their agreement with station-based estimates.

## Scientific approach

- Compare satellite-based reanalysis products with rainfall and temperature-based potential evapotranspiration estimates from 22 synoptic stations.
- Estimate aridity using the relationship between rainfall and potential evapotranspiration.
- Apply cumulative distribution function (CDF) matching to correct systematic differences.
- Assess agreement between corrected estimates and ground-based reference estimates.

## Published finding

The study reports an increase in R² from 0.69 to 0.87 for aridity estimates compared with station-based estimates after bias correction. This value is reported from the published article, not recalculated by this repository.

## Publication

Asilevi, P. J., Dogbey, F., Boakye, P., et al. (2024). Bias-corrected NASA data for aridity index estimation over tropical climates in Ghana, West Africa. *Journal of Hydrology: Regional Studies*, 51, 101610.

- [Version of record](https://doi.org/10.1016/j.ejrh.2023.101610)
- [University of Ghana institutional repository](https://ugspace.ug.edu.gh/items/532aea57-ec10-441c-a4ac-7b752efe8d6b)

## Research contribution

The published CRediT statement credits David Kofi Peprah with data curation and visualization. A separate author-contributions paragraph in the same article also lists D. K. P. under manuscript review and editing. The specific datasets and figures attributable to him remain to be confirmed. [Published article record](https://ugspace.ug.edu.gh/items/532aea57-ec10-441c-a4ac-7b752efe8d6b)

## Research materials and reproducibility

This repository is a research documentation companion, not a full replication package. Original analysis scripts, station observations and processed datasets are not included. Their availability and redistribution permissions must be established before release. The published result has not been recalculated.

## Reconstructed teaching implementation

`quantile_mapping.py` illustrates an empirical mapping from the modeled calibration distribution to the reference distribution. It uses aridity index (P / PET), tied-rank plotting positions, linear interpolation, and clipping outside the calibration range. The demonstration calibrates on the first 120 generated pairs and displays the empirical distributions of a separate 60 generated pairs. The original paper's processing, station splits and metrics require verified research inputs. A spatial evaluation with real observations would need a split that accounts for spatial and temporal dependence.

![Synthetic quantile-mapping example](figures/quantile-mapping.png)

From the repository root with Python 3.12:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python quantile_mapping.py --output results/quantile-mapping.png
python -m pytest -q
```

The illustration is entirely synthetic. The reported R² is historical. See the [provenance note](docs/provenance.md) for the status of candidate original inputs.
