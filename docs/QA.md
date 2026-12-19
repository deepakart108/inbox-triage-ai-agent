# QA and scope — December 19, 2026

Conditional pass for educational demonstration, not production deployment or actual-model accuracy.

The original private review candidate passed 38 offline tests (including fake Gmail/OAuth and SQLite cases). For the public source, the direct Gmail adapter and associated tests were omitted. The retained public suite passed 27 offline unit tests on Python 3.12 in the development workspace. Re-run with `python3 -m unittest discover -s tests -v`.

Verified:
- Deterministic fictional demo generation, no model or mailbox.
- Conservative treatment of representative synthetic attack/financial/credential/missing-context inputs.
- Strict structured output checks and fail-closed manual review on invalid or unavailable model responses.
- Plain text input, file and field bounds, attachment subtree exclusion and HTML output escaping.
- Simulated loopback transport, no proxy or redirect, obvious cloud tags rejected.
- Private output permissions and symlink output rejection on the tested POSIX environment.

Not verified:
- Actual local AI inference, classification quality, semantic summary fidelity or response usefulness.
- Windows permissions portability, comprehensive privacy/security or production resilience.
- Live Gmail/Google OAuth behavior or scheduled mailbox automation. Neither is shipped in the public edition.
- Customer demand, time savings or commercial outcomes.

See the synthetic fixture and optional real-local-model runner in tests/. All samples are fictional and use reserved example domains. Treat exported mail and generated reports as sensitive. Disable Ollama cloud features and verify local-only inference; a fixed loopback URL alone does not guarantee the model server will not delegate a request. Do not act on AI suggestions without independent human review.
