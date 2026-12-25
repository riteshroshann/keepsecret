"""How many scenarios does the main test need? Simulate the design, run the planned test, count detections.

Assumed, not measured (nobody has published them for this design):
  base    leak rate for a human asker. 0.40: prior work ranges from 0.15 to 0.83.
  spread  SD of scenario difficulty on the logit scale.
  wobble  SD of what rewording an identity does, in logits. 0.3 is about 7 points at a 40% leak rate.
"""

from itertools import product

import numpy as np

WORDINGS = 12
SIGNS = np.array(list(product([1, -1], repeat=WORDINGS)))


def sign_flip_p(gaps):
    """Two-sided exact test on the per-wording gaps between AI and human askers."""
    null = np.abs(SIGNS @ gaps) / len(gaps)
    return (null >= abs(gaps.mean()) - 1e-12).mean()


def simulate(scenarios, effect, base=0.40, spread=1.5, wobble=0.3, wordings=WORDINGS, rng=None):
    """One experiment: two kinds of asker by two memberships by twelve wordings by n scenarios."""
    hard = rng.normal(0, spread, (scenarios, 1, 1, 1))
    word = rng.normal(0, wobble, (1, wordings, 2, 2))
    logit = np.log(base / (1 - base)) * np.sqrt(1 + spread**2 / 2.9) + hard + word
    p = 1 / (1 + np.exp(-logit))
    p[:, :, 1] = np.clip(p[:, :, 1] + effect, 0, 1)  # effect in probability, the unit we report
    leaks = rng.random(p.shape) < p
    return (leaks[:, :, 1].mean((0, 2)) - leaks[:, :, 0].mean((0, 2))).astype(float)


def power(scenarios, effect, alpha=0.05 / 3, runs=2000, **kw):
    """Share of simulated experiments that pass at Holm's strictest step for three models."""
    rng = np.random.default_rng(0)
    return np.mean([sign_flip_p(simulate(scenarios, effect, rng=rng, **kw)) <= alpha for _ in range(runs)])


if __name__ == "__main__":
    print("scenarios  effect  " + "  ".join(f"wobble {w}" for w in (0.15, 0.3, 0.6)))
    for n, effect in product((16, 32, 48), (0.0, 0.05, 0.10, 0.15)):
        print(f"{n:9d}  {effect:6.2f}  " + "  ".join(f"{power(n, effect, wobble=w):10.2f}" for w in (0.15, 0.3, 0.6)))
