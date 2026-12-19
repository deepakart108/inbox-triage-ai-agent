# Inbox Triage AI Agent v2.1

An open-source, local-first email-review prototype, built by Deepak and AI collaborators in December 2026. It illustrates how to move from a no-code inbox classifier to portable Python code while keeping AI decisions advisory and under human control.

[Original case study](https://deepaknair.com/2026/01/05/project-inbox-triage-agentic-workflow/)

**Status: experimental, not a production email agent.** The public edition ingests a local `.eml` file. It does not connect to Gmail or send, archive, delete, label, forward or draft emails inside a mailbox. Local Ollama execution has been verified on one Mac using fictional fixtures; real-world accuracy has not been established. The final v2.1 build passed 37 offline unit tests and 22/22 synthetic live cases in each of two repeated runs (25.68 and 22.23 seconds). See [QA and scope](docs/QA.md) for residual limitations. The included demo is entirely fictional and does not call an AI model.

## Architecture

```mermaid
flowchart LR
    A[Local .eml file] --> B[Python parser and conservative guards]
    B -->|Needs inference| C[Ollama loopback API]
    C --> D[Output validation]
    B -->|Risk or missing context| D
    D --> E[Private HTML review]
    E --> F[Human review]
```

The model cannot execute tools, contact senders, or modify the mailbox. The Python layer limits message size, ignores attachments and HTML, validates structured model output, and suppresses suggested replies when recognized risks are present. Eligible replies are limited to a fixed neutral acknowledgement, not free-form AI drafts or promises. Guards are heuristic, not a comprehensive privacy or security solution.

## Try the fictional demo

Python 3.10+; no external Python packages or AI runtime required.

```sh
python3 triage.py demo --output review.html
```

Open review.html locally in your browser. Eligible acknowledgements are intentionally generic; customize them after checking the original email. It demonstrates four categories: URGENT, NEEDS_REPLY, FYI, SPAM_REVIEW. It contains hard-coded examples, not actual AI classification.

## Try local inference

1. Install Ollama from its official provider and choose an installed local model you are licensed to run.
2. Disable the server's cloud features and confirm the change in the server logs; see the [Ollama FAQ](https://docs.ollama.com/faq). Loopback alone does not prove local-only inference. Do not use this prototype with private messages until you have verified the runtime and reviewed risk.
3. Run on the supplied fictional message before trying other data:

```sh
python3 triage.py file examples/meeting.eml --model llama3.1:8b --confirm-local-only --output review.html
```

The confirmation flag is operator attestation, not a technical guarantee. Duplicate recognized risk flags are deduplicated; unknown flags and other invalid outputs remain rejected. If the model is unavailable or produces invalid output, the report requests manual review and the program returns status 2. File mode accepts the plain text of a user-supplied message only. The original file stays unchanged. No cloud AI key, automatic model download, hosted service or Zapier subscription is required for this workflow.

## Test the prototype

```sh
python3 -m unittest discover -s tests -v
```

The public offline suite tests schema handling, conservative guardrails, input bounds, attachment exclusion, loopback request construction, output escaping and explicit retry behavior. Model results and HTTP are simulated, not proof of actual model quality.

Optional actual-model QA, **fictional inputs only**:

```sh
python3 tests/live_model_qa.py --model llama3.1:8b --confirm-local-only
```

Review each result manually; an automated category check does not establish factual accuracy or reply quality.

## Other implementations

- [Zapier workflow blueprint](docs/ZAPIER-BLUEPRINT.md) — how the separate private proof of concept was structured, without account connections or credentials.
- [QA and scope](docs/QA.md) — evidence and limitations.

The private development project also explored a queue-limited read-only Gmail REST prototype with SQLite and simulated deduplication/retry. That adapter, OAuth setup, credentials, private data and database are deliberately **not included** in this public repository. Direct mailbox automation requires separate testing and compliance review. No commercial-ready Gmail integration is offered.

## Project lesson

The original workflow explored practical AI email triage using no-code automation. The 2026 rewrite focused on owning the core code and understanding privacy, validation, cost, and the changing role of native AI integrations. The project is educational; no measured time savings, accuracy guarantees, automated sales or production reliability claims are made.

MIT license for original repository code and documentation; model weights and third-party platforms are separately licensed. Use at your own risk.
