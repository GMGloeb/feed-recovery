# Snapshot Recovery Under Duplicate and Reordered Market Data

Two feeds can deliver the same update twice or lose it on both paths. A bounded reorder buffer handles the first case. The second requires an explicit invalid state. This note gives a replay invariant and checks it over finite event traces.

[Read the paper](main.pdf) · [Inspect the experiment](check.py)

Run `python3 check.py` with Python 3.10 or later. Build the manuscript with `tectonic main.tex`. All examples use constructed inputs.
