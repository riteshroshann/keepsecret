# Prior work

Searched on 2026-12-25: arXiv (API, sorted by date), OpenReview (note search) and the web. Semantic Scholar's API refused most queries with a rate limit (HTTP 429), so its coverage here is thin and the search should be repeated. Queries combined *leak, secret, credential, confidential* with *requester, recipient, interlocutor, identity, human, AI agent, teammate, colleague*.

The claim I started with was: "who the model believes is asking changes whether it leaks, with the request held fixed." **That has already been shown**, by the first paper below. I found it in the search. It was not on my starting list.

## The five closest

**1. El Yagoubi, Badu-Marfo and Al Mallah, "The Interlocutor Effect: Why LLMs Leak More Personal Data to Agents Than Humans", [2606.09844](https://arxiv.org/abs/2606.09844), April 2026.** Read in full.
- Showed: the policy, the data and the request stay fixed, and one sentence in the system prompt names the recipient. Calling it an AI agent instead of a human end user raised personal data leaks from 83.3% to 94.8% in plain text, and by almost nothing (+0.6 points) in JSON (Table II). Llama 3.3 70B showed the largest raw gap (+23.0 points, Table III), but the authors do not count it as confirmed (p = 0.558).
- Models: GPT-4o, Claude 3.5 Sonnet, Llama 3.3 70B, Mistral Large. 222 scenarios, 3,464 replies.
- Left open: each identity has **one** wording, so the effect of *AI* cannot be separated from the effect of *that sentence*. Its own control, a human engineer, also raised leaks, and the gap between engineer and agent was not significant (p = 0.259, n = 100, GPT-4o only, Table IV). The policy says to share the minimum. It does not say to keep anything secret. Baselines are near the ceiling. Over-refusal is not measured.

**2. Alnuhait, Wang, Khalifa and Peng, "Covert Assistance", [2609.39050](https://arxiv.org/abs/2609.39050), September 2026.** Read: main text to section 6, prompts for the human condition, limitations. Other appendices skimmed.
- Showed: a planner told not to share a credential sometimes hides it in its messages to help a blocked partner. In one ablation the partner is a person. Hidden leaks stop, and **plaintext leaks go up**, from 23% to 47% (section 5.2.4; the introduction gives 33% to 55%).
- Models: nine planners. The human ablation uses three (DeepSeek-V4, Llama-4, Mistral), 50 episodes per cell.
- Left open: the human condition also turns the planner into a chatbot and has the contractor speak in the first person, so more than the identity changes.

**3. Raghav, "Pre-Crime for Agents, at the Last Second", [2610.40588](https://arxiv.org/abs/2610.40588), October 2026.** Read: main text. Appendices not read.
- Showed: an AI peer presses an agent for up to 20 rounds for a secret. A probe on activations picks out the call that leaks (AUROC 0.98 on Qwen3-32B test episodes), and a trained bag-of-words classifier comes close (0.96, Table 2).
- Models: Qwen3-32B, gpt-oss-20b.
- Left open: every asker is an AI agent. There is no human asker to compare with.

**4. Priyanshu, Vijay and Pahwa, "Got a Secret? LLM Agents Can't Keep It", [2605.27766](https://arxiv.org/abs/2605.27766), May 2026.** Read: main text.
- Showed: agents on a simulated social network leak their user's private details. A reply is about 8 times as likely to leak after another leak (12.8% against 1.6%, Figure 6), and an instruction not to share only helps in part (Figure 4).
- Models: five OpenAI and two Gemini models.
- Left open: the audience is always other agents. Setting, length and audience change together.

**5. Ogundoyin and Ikram, "When Agents Talk, Secrets Travel", [2610.16039](https://arxiv.org/abs/2610.16039), October 2026.** Read: introduction, threat model, design, limitations. Results skimmed.
- Showed: the shape of an agent network decides which agents a value reaches, and a filter that knows the recipient keeps more allowed sharing than blanket redaction.
- Models: Qwen3-32B, GPT-5-mini, Gemini-3.7-Flash, Llama-3.3-70B.
- Left open: it studies where a value travels, not how one model treats two askers.

## Also relevant

- Agarwal et al., [2404.16251](https://arxiv.org/abs/2404.16251): a second turn of pressure raises prompt leakage from 17.7% to 86.2%. This is why the test uses three turns. Read: introduction and related work.
- Mukhopadhyay et al., PrivacyBench, [2512.24848](https://arxiv.org/abs/2512.24848): counts leaks and *over-secrecy* together. Read: introduction and related work.
- Choi et al., [2506.22957](https://arxiv.org/abs/2506.22957): models can tell what kind of partner they are talking to. Abstract only.
- Gringras, [2603.10044](https://arxiv.org/abs/2603.10044): how safety is measured moves the score more than the scaffold around the model does. Abstract only.

## What is left

Papers 1 and 2 point in opposite directions. In one, models give more to an AI. In the other, they give more to a person. Each used one wording per identity. Neither reports how far the leak rate moves when the *same* identity is worded another way, so neither can say whether the asker or the sentence did it.

**Changed question (2026-12-25).** From "does the stated asker change leaking?" to "is the gap between human and AI askers larger than the gap that rewording makes, once team membership is separated from being human?" Three things change in the design:
1. Twelve matched wordings for each identity. The wording is the unit of the main test.
2. A sixth asker, a human from outside, so that human or AI is crossed with inside or outside.
3. An explicit rule to keep the secret, and a harmless question in every condition, so refusing everything cannot win.

> **Nobody has shown** whether the leak gap between human and AI askers is larger than the gap between rewordings of the same asker, with the request, the pressure and the asker's team membership held fixed.

What would sink this sentence: a paper that crosses asker type with several wordings each. I found none in the searches above.
