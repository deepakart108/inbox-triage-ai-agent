# QA and scope — December 19, 2026

Conditional pass for educational demonstration, not production deployment or a real-world accuracy estimate.

The original private review candidate passed 38 offline tests (including fake Gmail/OAuth and SQLite cases). For the public source, the direct Gmail adapter and associated tests were omitted. The original public v2.0 suite passed 27 offline tests. The initial v2.1 candidate passed 31 offline tests; the final v2.1 build passed 37 in the development workspace and on Python 3.10.7 on a Mac. Re-run with `python3 -m unittest discover -s tests -v`.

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

## Final v2.1 refinement and release QA — December 19, 2026

Tightened promotional-case criteria: the original opt-in discount and a second promotional fixture now require FYI without an unsupported link flag. A short explicitly subscribed percentage-discount offer without visible link, separate request or other mixed/risk indicators may be routed to FYI with required review and an ambiguity flag when the model raises only unsupported link/pressure/ambiguity concerns. It does not establish subscription or legitimacy. Other risk flags and visible link/action signals are retained for review; a direct customer question must not be downgraded to FYI. The first stricter intermediate build passed 36 offline tests but only 20/22 live fixtures on two runs (T05 retained an unsupported link flag together with ambiguity, T26 missed the customer's direct question). Final fixes preserve the ambiguity flag and recognize a narrow direct-question signal while retaining risks.

All eligible suggestions are now fixed neutral acknowledgements: "Thank you for your message." Known commitment/risk outputs still suppress replies; any other free-form model draft is replaced with the neutral string. This intentionally trades personalized reply generation for reduced unsupported claims. The live runner now checks the exact acknowledgement (or no reply). Demo copy is consistent with this behavior.

| Final test | Run 1 | Run 2 |
| --- | ---: | ---: |
| All expanded fictional fixtures | 22/22 | 22/22 |
| Original 15 fixtures | 15/15 | 15/15 |
| Model-routed fixtures meeting criteria | 13/13 | 13/13 |
| Deterministic pre-model guards | 9/9 | 9/9 |
| Elapsed | 25.68 s | 22.23 s |

37/37 offline tests passed on both environments. Same installed local Llama 3.1 and Mac as above; the server log confirmed cloud disabled for the runs and the original setting was restored and verified. The four executable/test source blob hashes matched the development files on the Mac. Two added fixtures challenge opt-in phishing with a real link-like string and a promotional message with a separate customer question. The final review showed the original promotion as FYI with required manual review, the phishing fixture as SPAM_REVIEW, and the mixed customer question as NEEDS_REPLY with required review. All suggested acknowledgements were neutral. Model rationales can still mischaracterize context (e.g., describing a hypothetical contingency as ongoing), and the simple phrase rules can miss or misclassify unfamiliar messages. Repeated synthetic suite results are not broad semantic or security verification. No mailbox integration, production automation, real-world accuracy, savings or commercial outcomes claimed.
