import json
from src.stat_engine import StatEngine
from src.monte_carlo import simulate_crashes

with open("data/sample_salaries.json") as f:
    salaries = json.load(f)

engine = StatEngine(salaries)

print("Mean:", engine.get_mean())
print("Median:", engine.get_median())
print("Mode:", engine.get_mode())
print("Outliers:", engine.get_outliers())

for days in [30, 365, 10000]:
    crashes, prob = simulate_crashes(days)
    print(f"{days} days -> crashes: {crashes}, probability: {prob}")