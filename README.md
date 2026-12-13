# Two unresolved WISE infrared excesses

**Independent review requested · Ananay Batra · 13 December 2026**

Can background emission account for the measured flux near these two stars? Fitting the catalogued neighbours leaves a peak close to each star. A coincident source could still produce that peak. Neither a disk nor discovery priority has been established.

| AllWISE designation | TIC | W3 observed / stellar | W4 observed / stellar |
|---|---:|---:|---:|
| J212319.69−244039.2 | 302376036 | 12.47 | 100.53 |
| J191837.44+583027.0 | 243317118 | 5.61 | 44.72 |

These are catalogue fluxes divided by predictions from the six-band stellar fit. They are sensitive to the model and do not measure statistical significance. See [methods and alternatives](METHODS.md).

![Optical and infrared cutouts of the two target fields](results/Fields.png)

Each row shows the same sky position across bands. The optical cores have masking artifacts. Separate brightness scales help compare positions only.

## Reproduce the two main tests

With Python 3.12, run these commands from the project root.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python verify.py
```

After dependency installation, the check runs offline. It recomputes four 1,736-row grids and twelve neighbour fits in a temporary directory, then compares them with [archived results](results). This covers the two targets only. It does not replay the parent sky search or prove the interpretation.

## Contribute a check

Open an issue with the target, input data release, method, uncertainty and result. Corrections and negative results are welcome. The most useful checks are empirical WISE point response fits, forced photometry at competing positions and links to earlier studies. Include pixel scale and sky treatment when comparing images.

[Data notes](DATA.md)

AI assistance was used for code, analysis and writing. This exploratory work has not been peer reviewed.
