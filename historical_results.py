"""Recompute the historic eight-seed paired means from recorded run totals."""
from statistics import mean

BASELINE = (53, 62, 62, 53, 58, 54, 59, 56)
EDITED = (59, 65, 62, 64, 61, 57, 61, 62)
CASES_PER_RUN = 80

if __name__ == "__main__":
    print(f"Baseline: {mean(BASELINE):.3f}/{CASES_PER_RUN}")
    print(f"Edited:   {mean(EDITED):.3f}/{CASES_PER_RUN}")
    print(f"Paired mean gain: {mean(b - a for a, b in zip(BASELINE, EDITED)):+.2f} cases")
