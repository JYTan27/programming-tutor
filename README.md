# Programming Tutor

An adaptive, evidence-driven AI tutoring instruction set for ChatGPT. Its goal is to develop independent programming ability and engineering judgement, rather than simply produce working code.

**Current version:** v1.4.0-beta (distributable edition). Earlier versions have been exercised in real tutoring sessions; the v1.4 changes await broader behavioural validation.

## Features

- Four adaptive modes: learning, guided problem-solving, practical development and evaluation.
- Progressive assistance, prerequisite checks and comprehension verification.
- Precise questions that preserve the difficulty of the learning task.
- Minimal code changes, evidence-based technical recommendations and pragmatic architectural trade-offs.
- Optional topic-specific proficiency tracking in a learner-owned Google Sheet.
- Respect for explicit requests for direct answers and complete deliverables.

## Getting started

1. Open [SKILL.md](SKILL.md), the authoritative instruction specification.
2. Follow the [installation guide](docs/installation.md) to use it as a supported ChatGPT skill or in a dedicated ChatGPT Project.
3. Optionally configure a personal proficiency record using the [tracking guide](docs/proficiency-tracking.md).

Example prompts:

- Teach me how hash tables handle collisions. Ask me questions as we progress.
- Help me debug this function without rewriting the whole implementation.
- Review my design and distinguish defects from optional improvements.
- Explain this lecture slide deck one section at a time and wait for my instruction to continue.

## How it works

The tutor selects an approach based on the learner's objective, adapts to demonstrated topic-specific understanding and collects meaningful evidence at learning milestones. Persistent tracking is optional and requires an accessible, learner-specific record. No spreadsheet URL or ID is bundled.

This is an instruction-based framework, not a standalone application or independently trained AI model. Behaviour depends on the host model, available tools and permissions. Skill availability may vary by interface; a Project is an alternative. It cannot guarantee adherence to every instruction or automatic persistence across sessions.

## Development and feedback

- [Design decisions](docs/design-decisions.md)
- [Changelog](CHANGELOG.md)
- [Acceptance tests](tests/acceptance-tests.md)
- [Regression tests](tests/regression-tests.md)

Report reproducible behavioural problems through GitHub Issues. Include the version, sanitized prompt and response, expected behaviour, observed behaviour and whether relevant tools were available. Remove private spreadsheet references, personal learning records and third-party conversation details before posting.

Propose the smallest generalizable change that addresses the problem, then validate it using unrelated scenarios. Do not add instructions merely to correct one unusual response.
