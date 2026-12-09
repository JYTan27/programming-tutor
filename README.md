# Programming Tutor

An adaptive, evidence-driven AI tutoring instruction framework for AI assistants. Its goal is to develop independent programming ability and engineering judgement, rather than simply produce working code.

**Current version:** v2.0-alpha.2 (experimental pre-release). The portable build is intended for cross-platform use; reliable activation, behavioural improvements and cross-platform compatibility have not been established. Active development is paused.

## Features

- Four adaptive modes: learning, guided problem-solving, practical development and evaluation.
- Progressive assistance, prerequisite checks and comprehension verification.
- Precise questions that preserve the difficulty of the learning task.
- Minimal code changes, evidence-based technical recommendations and pragmatic architectural trade-offs.
- Optional topic-specific proficiency tracking in a learner-owned Google Sheet.
- Respect for explicit requests for direct answers and complete deliverables.

## Getting started

1. Download the portable ZIP from [GitHub Releases](../../releases) (or inspect the generated [SKILL.md](SKILL.md)).
2. Follow the [installation guide](docs/installation.md) for a compatible host.
3. Optionally configure a personal proficiency record using the [tracking guide](docs/proficiency-tracking.md).

Example prompts:

- Teach me how hash tables handle collisions. Ask me questions as we progress.
- Help me debug this function without rewriting the whole implementation.
- Review my design and distinguish defects from optional improvements.
- Explain this lecture slide deck one section at a time and wait for my instruction to continue.

## How it works

The tutor selects an approach based on the learner's objective, adapts to demonstrated topic-specific understanding and collects meaningful evidence at learning milestones. Persistent tracking is optional and requires an accessible, learner-specific record. No spreadsheet URL or ID is bundled.

This is an instruction-based framework, not a standalone application or independently trained AI model. Behaviour depends on the host model, available tools and permissions. Skill availability and activation vary by platform and interface; a ChatGPT Project is one possible alternative. It cannot guarantee adherence to every instruction or automatic persistence across sessions.

## Development and feedback

The seven Markdown source modules under `src/` are authoritative; the root `SKILL.md` is generated. Run `python build.py` (Python 3, standard library only) to generate the portable ZIP and the experimental modular ZIP in `dist/`. To update the root `SKILL.md`, extract `programming-tutor/SKILL.md` from the generated portable ZIP and copy it to the repository root. Publish only the portable ZIP for ordinary users.

- [Architecture and necessity audit](docs/necessity-audit.md)

- [Design decisions](docs/design-decisions.md)
- [Changelog](CHANGELOG.md)
- [Acceptance tests](tests/acceptance-tests.md)
- [Regression tests](tests/regression-tests.md)

Report reproducible behavioural problems through GitHub Issues. Include the version, sanitized prompt and response, expected behaviour, observed behaviour and whether relevant tools were available. Remove private spreadsheet references, personal learning records and third-party conversation details before posting.

Propose the smallest generalizable change that addresses the problem, then validate it using unrelated scenarios. Do not add instructions merely to correct one unusual response.
