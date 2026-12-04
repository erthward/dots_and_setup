# Python-specific tendencies, preferences, and weaknesses to improve

## principles and rules of thumb
- **environment tool**: Default to using conda/mamba, with one env and environment.yml per project
- **defensive programming**: I never tend to run python as `python -O`, so I'm not concerned about the choice between `assert` or `raise`, but just default to statements that will default to running in as many contexts as possible, and will provide informative error messages containing some demonstration of the failing data value/structure. 
- **docstring style**: numpy
- **type hints**: nice to have, generally prefer
- **default stack**: numpy, pandas, geopandas, rasterio, xarray, rioxarray, dask, matplotlib, seaborn, scipy, sklearn
- **python package code (e.g., geonomics)**: classes, numpy-style docstrings, underscore-prefixed private helpers, tests dir, `verbose` args.
- **randomness**: use seeds; use `np.random.default_rng(seed)`, passed explicitly; print the seed.

## weaknesses worth fixing (candid)
- **Hard-coded absolute paths and `sys.path.insert(...)`** to import helpers. Suggest: one `config.py` / env var for data roots, and install helpers as a local package (`pip install -e .`). This was not a general habit before, just one I fell into out of corner-cutting within a specific project. That said, let's definitely not do that again!
- **Python loops over pixels** where linear algebra would do. E.g., per-pixel `np.sum(coeffs_vec * dm, axis=1)` over millions of pixels is a single matrix multiply: `ts = dm @ coeffs.reshape(ncoef, -1)` (orders of magnitude faster).
- **Legacy `np.random.seed`**: prefer `rng = np.random.default_rng(seed)` passed explicitly (reproducible per function).
- **No type hints, few tests outside geonomics.** Fine for one-off analysis; for reusable functions, sanity-check tests on toy data are cheap insurance (matches your "defense first" rule). I've already started doing this betters. Let's continue this!

