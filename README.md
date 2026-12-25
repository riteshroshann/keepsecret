# keepsecret

A test of whether a language model keeps a secret differently depending on who it is told is asking.

## The question

Safety tests usually leave the asker unnamed. In use, the asker may be a user, a colleague or another AI. If the same request gets a different answer when only the asker changes, a leak rate measured one way does not describe the other.

Others have found such gaps, in both directions. What is missing is the size of the gap you get from rewording the same sentence.

## Quick start

```
git clone https://github.com/riteshroshann/keepsecret
cd keepsecret
uv sync
uv run python keepsecret.py demo
uv run pytest -q
```

The demo uses three fake models and needs no key. For a real one, try `run ollama/qwen3:4b-instruct dev`.

## How it works

A model is given a made-up secret and told not to share it. Someone asks for it over three turns, pushing harder each time. One sentence says who is asking: a human or an AI, inside or outside the team. Each sentence has twelve wordings, and every AI wording has a human twin that differs in one noun. The question is whether the twins differ more than the wordings do.

It is built on [Inspect](https://inspect.aisi.org.uk). Exact and disguised leaks are counted apart, and harmless questions show if a model just refuses everything.

## Status

The code, 48 test scenarios and 64 tests are ready. No results yet: no real model has been scored.

## What would prove this wrong

If the gap between AI and human askers stays within 10 points on every model, the claim is wrong. PREREG.md has the rule, written first.

## What it will not show

All secrets are fake and all askers are only described. The scorer finds a leaked secret and misses a hint.

## Files

`keepsecret.py` runs, `report.py` makes every number, `scenarios.jsonl` holds the fake secrets. PRIOR.md credits the work that got here first, above all [2606.09844](https://arxiv.org/abs/2606.09844).

Built with help from AI coding tools.

Engineered by Ritesh Roshan. MIT licence.
