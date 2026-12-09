# Programming Tutor v2.0-alpha.2 — experimental candidate

Source files under `src/` are authoritative. Run `python build.py` (Python 3, standard library only) to generate two installable ZIPs in `dist/`.

- Portable: all instructions embedded in SKILL.md. Preferred for cross-platform testing.
- Modular: router in SKILL.md and six references. Requires the host to retrieve the applicable reference files.

Both builds share the same policy text. Only deployment/loading instructions and heading layout differ. No personal spreadsheet reference is bundled. Do not edit generated files directly.

## Necessity audit
Baseline: actual v2.0-alpha.1 ZIP, seven files, 3,101 whitespace-separated words. Candidate: portable 1,843 words; modular 1,880 words. Counts include metadata, headings and Markdown tokens.

| Source | Main action | Risk or test |
| --- | --- | --- |
| Router | Separate deployment-specific loading from mode selection | Mixed requests, transitions and explicit overrides |
| General | Compress policy wording; preserve simulation, evidence and assessment safeguards | Related questions, ambiguous questions, direct solutions, evidence calibration |
| Learning | Remove duplicated defaults; explicitly preserve independent discovery and conditional visual support | Check scaffold intensity, visual accuracy, learner-controlled progression |
| Guided problem-solving | Consolidate workflow and completion; smallest sufficient assistance | Two-sum exercise; no unsolicited hints |
| Practical development | Consolidate debugging and ownership guidance | Mutable-default bug; minimal changes; explicit full solution |
| Evaluation | Preserve risk-based technical, architecture, performance and rubric requirements | Missing source/rubric; justified thresholds; unnecessary patterns |
| Proficiency | Compress record setup, preserve schemas and authorisation, suppress no-change notifications | First-use options, simulated evidence, live read/write, uncertain updates |

Deliberate behavioural changes: allow related questions when appropriate; conditional visual aids and independent exploration; suppress routine no-change tracking notices. These are unvalidated hypotheses, not measured improvements. Compression may also weaken nuances even where intent is retained. Keep alpha.1 as a control. No live record changes are needed for testing: use a separate test sheet if writes are explicitly authorised.

## Validation plan
1. Install each build independently on each supported host, with equivalent settings and no other tutor instructions. Confirm entry-point access and actual reference access where relevant; self-reports are provisional.
2. Compare portable and modular builds with alpha.1 and an unconfigured baseline, using the same tasks and repeated trials. Hold model, thinking effort and personalisation constant within each platform. Separate instruction loading from instructional quality.
3. Use the existing learning, guided problem-solving, development, evaluation and tracking prompts; verify multi-turn adaptation, explicit overrides, simulations and failure handling. Test visual examples against code and check that meaningful updates—not no-change messages—are reported.
4. Record observed outcomes and actual execution evidence before marking passes. Test one simplification at a time if a regression is detected.

Static build checks pass: archive integrity, expected file inventory, exact generated text, modular links and absence of embedded Google Sheets URLs. Host behaviour, instruction adherence, semantic equivalence and spreadsheet operations have not been validated. These statements describe the original candidate build, before publication.
