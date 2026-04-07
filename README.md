# Statistical Engine

A lightweight Python library for descriptive statistics and Monte Carlo simulation. Built to analyze numerical datasets — including outlier detection, central tendency measures, and probabilistic crash simulations.

---

## Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Features](#features)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Monte Carlo Simulation](#monte-carlo-simulation)
- [Running Tests](#running-tests)
- [Sample Data](#sample-data)

---

## Overview

Statistical Engine provides a clean, class-based interface for computing common statistical metrics on any numeric dataset. It also includes a Monte Carlo module for simulating probabilistic events over time — demonstrated here with a daily crash probability model.

---

## Project Structure

```
statistical_engine/
├── data/
│   └── sample_salaries.json       # Sample numeric dataset (salary values)
├── src/
│   ├── stat_engine.py             # Core StatEngine class
│   ├── monte_carlo.py             # Monte Carlo crash simulation
│   └── _init_.py
├── tests/
│   ├── test_stat_engine.py        # Unit tests for StatEngine
│   └── _init_.py
├── main.py                        # Entry point / demo script
└── README.md
```

---

## Features

### StatEngine

| Method | Description |
|---|---|
| `get_mean()` | Arithmetic mean of the dataset |
| `get_median()` | Median value (handles even/odd lengths) |
| `get_mode()` | Most frequent value(s), or a message if all values are unique |
| `get_variance(is_sample=True)` | Sample or population variance |
| `get_standard_deviation(is_sample=True)` | Sample or population standard deviation |
| `get_outliers(threshold=2)` | Values beyond N standard deviations from the mean |

### Monte Carlo Simulation

Simulates a sequence of daily events where each day has a fixed probability of a "crash" occurring. Returns the total crash count and the empirical probability over the simulated period.

---

## Getting Started

No external dependencies required. Uses only Python standard library modules (`math`, `collections`, `random`, `json`).

**Requirements:** Python 3.7+

Clone or download the project, then run from the `statistical_engine/` directory:

```bash
python main.py
```

---

## Usage

```python
from src.stat_engine import StatEngine

data = [2000, 2500, 3000, 50000, 60000, 2200]

engine = StatEngine(data)

print(engine.get_mean())               # Arithmetic mean
print(engine.get_median())             # Median
print(engine.get_mode())               # Mode(s)
print(engine.get_variance())           # Sample variance (default)
print(engine.get_standard_deviation()) # Sample std deviation
print(engine.get_outliers())           # Values > 2 std devs from mean
```

### Outlier Detection

Outliers are identified using the standard deviation method. Any value more than `threshold` standard deviations away from the mean is flagged.

```python
# Custom threshold (e.g., 3 sigma)
engine.get_outliers(threshold=3)
```

### Variance & Standard Deviation

Both methods support switching between sample and population calculations:

```python
engine.get_variance(is_sample=True)           # Sample variance (default)
engine.get_variance(is_sample=False)          # Population variance

engine.get_standard_deviation(is_sample=True) # Sample std dev (default)
engine.get_standard_deviation(is_sample=False)# Population std dev
```

### Error Handling

`StatEngine` raises errors on invalid input:

```python
StatEngine([])          # raises ValueError: "Data cannot be empty."
StatEngine(["a", "b"])  # raises TypeError: "No valid numeric data found."
```

Non-numeric values in a mixed list are silently filtered out, keeping only `int` and `float` values.

---

## Monte Carlo Simulation

```python
from src.monte_carlo import simulate_crashes

crashes, probability = simulate_crashes(days=365)
print(f"Crashes: {crashes}, Probability: {probability:.4f}")
```

The simulation runs for the given number of days. Each day has a 4.5% (`0.045`) chance of a crash occurring. Returns:

- `crashes` — total number of crash events
- `probability` — empirical crash rate (`crashes / days`)

Example output:

```
30 days   -> crashes: 1,  probability: 0.0333
365 days  -> crashes: 17, probability: 0.0466
10000 days -> crashes: 449, probability: 0.0449
```

Results vary per run due to the stochastic nature of the simulation.

---

## Running Tests

From the `statistical_engine/` directory:

```bash
python -m unittest discover tests
```

Or run the test file directly:

```bash
python -m unittest tests/test_stat_engine.py
```

Current test coverage includes:

- Mean calculation
- Median for even-length datasets
- Median for odd-length datasets
- Empty data validation (`ValueError`)

---

## Sample Data

`data/sample_salaries.json` contains 50 salary values ranging from ~2,000 to 190,000, intentionally designed with a bimodal distribution and high-value outliers to demonstrate the outlier detection and statistical spread capabilities of the engine.
