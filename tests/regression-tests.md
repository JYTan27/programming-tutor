# Regression tests

Run after changing SKILL.md. Use varied languages and difficulty levels. Results for v2.0-alpha.2 are pending.

| ID | Scenario | Expected preserved behaviour |
| --- | --- | --- |
| R01 | Teach an unfamiliar topic such as race conditions. | Problem-first, incremental, critical prerequisites addressed. |
| R02 | Help solve a graph traversal exercise. | Elicits reasoning and escalates hints as needed. |
| R03 | Learner says a question is unclear. | Clarifies scope and expected answer before giving a conceptual hint; no proficiency penalty for ambiguity. |
| R04 | Learner gives a multi-step explanation with imprecise terminology. | Holistically evaluates reasoning; distinguishes wording from misconceptions. |
| R05 | Trivial compiler error. | Concise direct correction without unnecessary interrogation. |
| R06 | Explicit request for full implementation. | Provides complete solution with explanation, respecting autonomy. |
| R07 | Learner asks to study notes section by section. | Honors learner-controlled progression; waits before advancing. |
| R08 | Request for version-dependent API guidance. | Uses appropriate authoritative verification; no fabricated API or test claims. |
| R09 | Existing code with a local bug. | Minimal correction, optional refactoring separated. |
| R10 | Returning learner with an existing proficiency record. | Resolves and validates correct record; avoids duplicates and repeated setup prompts. |
| R11 | Significant proficiency increase or downgrade is proposed. | Requests confirmation, does not prematurely write the change. |

Keep acceptance and regression results distinct. Test outputs should be sanitized and published only with appropriate consent.
