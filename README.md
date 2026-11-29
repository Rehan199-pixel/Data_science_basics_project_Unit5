# Retail Sales Insights — Data Science Dashboard

The required **`retail_insights.ipynb`** contains explanatory Markdown, explicit library operations, executed numerical output, and inline figures. A reusable module and CLI also export the same analysis as CSV files and PNG charts. All data is synthetic, not real sales.

## Requirements and local setup

Python **3.10+** (3.11 recommended). Open this folder in VS Code, PyCharm, or a terminal. In VS Code, choose the `.venv` interpreter using **Python: Select Interpreter**.

```bash
python --version
python -m venv .venv
```

Activate the environment:
- macOS/Linux: `source .venv/bin/activate`
- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- Windows Command Prompt: `.venv\Scripts\activate.bat`

Install the data-science/Jupyter dependencies:

```bash
python -m pip install -r requirements.txt
```

Run from this repository's root:

```bash
python retail_analysis.py
```

If your system uses `python3` or `py` instead of `python`, substitute that command consistently. If PowerShell blocks activation, use `.venv\Scripts\python.exe` directly instead of changing your system security policy.

## Assignment requirements covered

1. **NumPy:** seed 42, 30 normal-distributed daily revenues, Poisson customer counts, and vectorized revenue/customer division. A local `default_rng` preserves global RNG state. Revenue is clipped to >=0 and customer counts to >=1.
2. **Pandas:** a five-column DataFrame; validation; mean, median, sample standard deviation (`ddof=1`); and `groupby()` totals.
3. **Matplotlib:** one figure with two subplots (1×2), including a daily line chart and location-total bar chart.
4. **Seaborn:** whitegrid theme, customer/revenue regression plot, and revenue/customer boxplot by location.

## Usage notes and testing scope

### Open and re-execute the notebook
```bash
python -m jupyterlab retail_insights.ipynb
```
Select the virtual-environment Python kernel, then **Restart Kernel and Run All Cells**. Run it from the repository root so `retail_analysis.py` can be imported. The downloaded notebook already includes outputs.

Headless re-execution:
```bash
python execute_notebook.py
```
This saves fresh inline output into `retail_insights.ipynb`. It requires the `python3` Jupyter kernel. If your environment cannot find it, install one:
```bash
python -m ipykernel install --user --name python3 --display-name "Python 3"
```

### Export reports without Jupyter
```bash
python retail_analysis.py --seed 42 --output-dir outputs
```
Creates/replaces three CSVs (`retail_data.csv`, `revenue_statistics.csv`, `location_totals.csv`) and three PNGs (`revenue_overview.png`, `customers_regression.png`, `revenue_per_customer.png`). On a headless Linux system, prefix the command with `MPLBACKEND=Agg` if needed. The `outputs/` directory is intentionally ignored by Git.

### Interpretation and limitations
- Each day is assigned one random location, not four store observations per day. Unequal day counts confound totals: do not claim the highest total is the best-performing store.
- Customer counts and revenue are generated independently. The regression is descriptive, not evidence of a causal relationship. No bootstrap confidence interval is shown.
- Values are arbitrary currency units. The small simulated month does not support real business decisions.
- `validate_data` rejects missing/nonfinite values, unknown locations, invalid counts/days, and inconsistent ratios rather than silently repairing imported data.
- Sample standard deviation is undefined for one row; the normal assignment dataset has 30 observations.
- Broad dependency ranges are in `requirements.txt`; `requirements-tested.txt` records the exact direct library versions used for the delivered notebook. It is not a full transitive lockfile. Plot rendering may vary slightly across library/platform versions.

Tests check reproducibility, known statistics, grouped totals, array ratios, invalid input, chart structure, and all CLI exports. GitHub Actions additionally executes the notebook.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

Tests use the standard-library `unittest` runner and run without interactive input. `.github/workflows/tests.yml` is configured to run the tests on Python 3.10, 3.11, 3.12, and 3.13 for pushes and pull requests. The delivered code was tested locally on Python 3.13.18; remote Actions runs have not been started or verified.

## Repository contents

- `retail_analysis.py` — implementation and entry point.
- `tests/` — automated regression tests.
- `requirements.txt` — setup dependencies.
- `.github/workflows/tests.yml` — continuous-integration configuration.
- `README.md` — setup, usage, scope, and limitations.

## Learning note

Prepared from the supplied Unit 5 assignment brief. Study the code, run the tests, and adapt it as needed under your course's submission and AI-assistance rules. No author name, license, GitHub account, or institutional affiliation has been invented.

Additional deliverables: `retail_insights.ipynb`, `execute_notebook.py`, and `requirements-tested.txt`.
