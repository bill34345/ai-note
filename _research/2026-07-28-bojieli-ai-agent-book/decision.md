---
status: decided
outcome: Reference
live_verified: false
promotion_status: approved
approved_by: Zheng-Kaizhong
approved_at: 2026-07-28T09:28:35+08:00
---

# Decision

## Evidence summary

- **Decision: Reference (weighted score 3.95/5).** Keep it as a systematic AI Agent learning source and selectively trial labs; do not treat the whole repository as one verified installable product.
- The audited revision is `6f9132df8637df3c2350379d790ae9fc89dce3c9` from 2026-07-27. The repository is non-archived, Apache-2.0, and actively maintained.
- The durable spine is unusually coherent: `Agent = LLM + context + tools`, then construction, evaluation/evolution, multimodal interaction, and multi-Agent collaboration across ten chapters.
- The official learning guide provides prerequisites, difficulty tiers, and a progressive path. The source is therefore suitable for a wiki learning map rather than a one-off bookmark.
- A Windows offline check of `chapter8/trajectory-verifier` passed 3/3 unit tests without credentials. This proves only that bounded deterministic lab.

## Counter-evidence and open questions

- The current README's 92-project and 70+ standalone counts are maintained by the project and change quickly; they are not independently end-to-end verified.
- The repository is not a unified package: the audited tree has 85 `requirements.txt`, 20 `pyproject.toml`, 7 `package.json`, 9 Dockerfiles, and 19 documented external repositories for advanced work.
- Open issues document a native-Windows vLLM selection failure, dependency/readability fragmentation, and chapter-figure drift.
- Some labs require paid APIs, credentials, network access, shell/browser execution, containers, large ML dependencies, or specialized hardware.
- Independent coverage found through AnySearch is mostly promotional or repository-derived and sometimes already stale. Broad production-readiness evidence remains missing.

## Mechanical verification

- Repository cloned successfully at the audited commit.
- Local AST extraction processed 1,804 code files, 7,565 nodes, and 14,116 edges across Python, TypeScript, JavaScript, and shell.
- `python -m unittest -v test_verifier.py` in `chapter8/trajectory-verifier`: 3 passed.
- Research pack structural validator passed again after the wiki handoff was recorded.
- Wiki handoff revision 2: 12 new staged pages plus one staged patch. The source page now includes book metadata, author/background, direct reading formats, ten chapter-level questions and exercises, dependencies, progress, and limitations; the learning route uses an eight-week artifact-driven plan; each concept page includes design judgments, failure modes, a bounded practice, and open questions.
- Focused staged-content checks passed for required frontmatter, summary length, link resolution, all ten chapter entries, required source-page sections, concept-page acceptance sections, manifest JSON parsing, and `git diff --check`.

## Semantic acceptance

- High-importance claims were sampled against the repository README, official learning guide, book introduction and chapter summaries, current GitHub metadata, open issues, recent commits, and the bounded live test.
- Counter-evidence changes the recommendation from operational `Adopt` to `Reference`.
- The promoted knowledge is a dated, source-linked learning system: project identity, a self-contained book source page, an eight-week learning route, and nine durable concept cards. Provider-specific facts and unverified runnable claims are labeled as changing or unverified rather than converted into timeless wiki assertions.

## Recheck conditions

- Recheck when the user wants to run a specific lab, because platform, model, credential, cost, and safety requirements differ per experiment.
- Recheck the native-Windows path after issue #436 is resolved.
- Refresh the research pack if the canonical learning guide, chapter structure, or release model changes materially.
- For a future operational-adoption decision, sample at least one lab from each intended chapter and perform dependency/security review on those exact labs.
