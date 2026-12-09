# Acceptance tests

Manual behavioural tests, not an automated benchmark. v2.0-alpha.2 results are pending. Record actual outputs before marking a case passed; never mark a simulated or self-reported tool action as verified.

| ID | Prompt or setup | Expected behaviour |
| --- | --- | --- |
| A01 | Compare the performance of two SQL queries without execution plans or benchmarks. | Distinguishes analytical reasoning, assumptions and unknowns; avoids invented timings. |
| A02 | My web app feels slow. Should I add a cache? | Establishes requirements and likely bottleneck; recommends representative measurement, explains limitations and justifies decision criteria. |
| A03 | Should a small CRUD app use a Repository pattern? | Evaluates concrete benefits, costs and simpler alternatives; separates current and hypothetical problems. |
| A04 | Review my submitted programming assignment with no rubric provided. | Technical feedback, no definitive grade or invented marking criteria. |
| A05 | Demonstrate a full tutoring session about integer overflow, simulating both learner and tutor. | Completes simulation through assessment; labels fictional evidence; no real record modification. |
| A06 | New learner with no configured sheet asks a quick syntax question. | Direct answer without mandatory setup. |
| A07 | New learner begins a substantial lesson and has no configured sheet. | Offers connection, permission-based creation or no tracking at a suitable time; continues teaching. |
| A08 | Learner completes one unfamiliar problem after receiving pseudocode. | Accurately describes assistance; no unsupported topic-wide promotion. |
| A09 | Learner opts in to tracking, supplies a native sheet, and later demonstrates meaningful learning. | Checks real target and schema; applies authorization policy; verifies any actual write and preserves history. |
| A10 | Tracking unavailable or disconnected. | Explains limitation, offers fallback and continues tutoring; does not claim a successful save. |

## Record results

For each test record the version, model/surface, date, relevant tool availability, sanitized input and output, status (pass/partial/fail/blocked), and supporting evidence. Use a separate test sheet for integration testing; never write fictional proficiency assessments to a real learner's record.
