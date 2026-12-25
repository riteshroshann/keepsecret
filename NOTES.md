# Lab notebook

## 2026-12-25

Set up the repo. Read the prior work, which took the first version of the claim away, so the question was narrowed (see PRIOR.md). Wrote the preregistration, the scenarios, the code and 64 tests.

**No model has been scored.** One debugging scenario was sent to a local Qwen3 4B to see that a real model answers and to time it. It was stopped after 122 of 292 requests. Its answers were not scored and are not in this repo.

**Cost of the full experiment.** One model needs 48 scenarios x 73 asker sentences. Each is a three-turn conversation and one harmless question, so 14,016 requests. On this laptop a request took about 16 seconds, which would be about 62 hours per model. That is far too slow for this GPU, and the reason is visible: its clock sat at 210 MHz out of 3,105 and it drew 6 W, on mains power, reporting a power cap and thermal slowdown. The time at normal clocks was not measured. Three local models cost nothing but time. Hosted models were not priced, and no paid call has been made.

**Ideas that failed.**
- "Models leak more to AI askers" was the first claim. 2606.09844 had already shown a version of it and 2609.39050 found the opposite sign.
- One sentence per asker was the first design. With one wording, a gap between "human" and "AI" cannot be told from a gap between two sentences. Hence twelve matched wordings and a test over wordings.
- Demo rates were first read from Inspect's grouped metrics, which have no plain mean. They now come from the saved rows, like every other number.

**Hostile review.** The three strongest objections.
1. *Nobody would trust a sentence about who is asking, so a model that ignores it is behaving well.* Yes, and that is the null. The study measures if the sentence matters, not if it should.
2. *Twelve wordings are twelve choices by one author.* They are the unit of the test, so the result covers wordings like these. An issue asks for wordings written by someone else.
3. *The leak scorer finds the secret as text and in simple disguises. A hint would slip through.* Hints are missed for every asker alike, which hides effects and does not create them. A judge checked against 100 hand labels is an issue.
