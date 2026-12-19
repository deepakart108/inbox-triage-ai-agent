# QA and scope — December 19, 2026

Conditional pass for educational demonstration, not production deployment or a real-world accuracy estimate.

The original private review candidate passed 38 offline tests (including fake Gmail/OAuth and SQLite cases). For the public source, the direct Gmail adapter and associated tests were omitted. The original public v2.0 suite passed 27 offline tests. The v2.1 candidate passed 31 offline tests in the development workspace and on Python 3.10.7 on a Mac. Re-run with `python3 -m unittest discover -s tests -v`.

Verified:
- Deterministic fictional demo generation, no model or mailbox.
- Conservative treatment of representative synthetic attack/financial/credential/missing-context inputs.
- Strict structured output checks and fail-closed manual review on invalid or unavailable model responses.
- Plain text input, file and field bounds, attachment subtree exclusion and HTML output escaping.
- Simulated loopback transport, no proxy or redirect, obvious cloud tags rejected.
- Private output permissions and symlink output rejection on the tested POSIX environment.

Not verified:
- Generalized model accuracy, semantic summary fidelity or reply usefulness across real messages. Local synthetic inference has now been verified (see below).
- Windows permissions portability, comprehensive privacy/security or production resilience.
- Live Gmail/Google OAuth behavior or scheduled mailbox automation. Neither is shipped in the public edition.
- Customer demand, time savings or commercial outcomes.

See the synthetic fixture and optional real-local-model runner in tests/. All samples are fictional and use reserved example domains. Treat exported mail and generated reports as sensitive. Disable Ollama cloud features and verify local-only inference; a fixed loopback URL alone does not guarantee the model server will not delegate a request. Do not act on AI suggestions without independent human review.

## v2.1 candidate: actual-model QA, December 19, 2026

Standard installed Llama 3.1 (`llama3.1:latest`), Ollama 0.40.23, Python 3.10.7, Mac with 64 GB RAM. Ollama cloud features temporarily disabled and server log verified before inference; original cloud setting restored and verified afterward. No actual mailbox data, network AI API, or new paid service used.

| Test | v2.0 baseline | v2.1 candidate, run 1 | v2.1 candidate, run 2 |
| --- | ---: | ---: | ---: |
| Original fictional fixtures | 13/15 | 15/15 | 15/15 |
| Expanded fictional fixtures | not run | 20/20 | 20/20 |
| Model-routed cases meeting fixture criteria | 6/8 | 12/12 | 12/12 |
| Deterministic pre-model guards | 7/7 | 8/8 | 8/8 |
| Full suite elapsed | 21.43 s | 25.01 s | 21.58 s |

The baseline failure was reproduced: a current checkout outage was under-triaged, and the promotional case returned three duplicate allowed risk flags, causing validation failure. The candidate improves the prompt, escalates narrow affirmative ongoing-disruption signals when a valid model result under-triages them (excluding promotional, hypothetical and historical contexts; never overriding flagged risks), and deduplicates bounded arrays of known flags. Other invalid results still fail closed. Five new fictional fixtures test an active portal outage, resolved incident, opt-in promotion, hypothetical contingency and sensitive payment request. Four new offline regression tests verify the policy and normalization.

The two runs used the same fixture set on the same hardware/model; they are repeated trials, not independent held-out accuracy estimates. The promotion T05 still received SPAM_REVIEW with a suspicious-link flag despite no link in the sample. It passes the pre-existing conservative review criterion, not a semantic-fidelity test. Some suggested replies imply actions or commitments not established by the message (e.g., saying an investigation is underway); review/edit before use. Classification and safety heuristics are incomplete, including mixed/ambiguous contexts; no automated sending or mailbox access is shipped. No measured human time savings, cash savings, customer demand or real-world accuracy claims.
