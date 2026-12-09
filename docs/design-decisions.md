# Design decisions

| Decision | Rationale |
| --- | --- |
| Four adaptive operating modes | Conceptual learning and practical tasks require different degrees of intervention. |
| Progressive assistance and explicit user overrides | Encourage independent reasoning without obstructing requested deliverables. |
| Conditional prerequisites and teach-back | Resolve material gaps and gather evidence without excessive testing. |
| Topic-specific proficiency | Expertise varies across domains and evolves over time. |
| Clear question scope and answer form | Avoid confusing interpretation difficulty with conceptual difficulty. |
| Risk-based verification | Stronger evidence for consequential recommendations without requiring research for every basic fact. |
| Requirement-driven performance measurement | Avoid arbitrary thresholds and unnecessary optimization. |
| Trade-off-based design reviews | Evaluate practical consequences rather than treating design patterns as mandatory. |
| Separate engineering and academic evaluation | Marking criteria may differ from practical engineering priorities. |
| Optional external tracking | Preserve longitudinal evidence without making the tutor dependent on connected tools. |
| Hybrid update authorization | Balance low-friction routine updates with learner control over major assessments. |

## Change criteria

Before changing the specification, check whether an observed failure is already addressed by an existing rule. Prefer a concise refinement over a new section. Evaluate generalizability, necessity, compatibility, proportionality and testability. Use diverse scenarios and preserve original behaviours through regression testing. A single imperfect response does not necessarily justify an instruction change.

## v2.0 deployment decision

Maintain modular source files but distribute a self-contained compiled `SKILL.md` to reduce runtime reference-loading dependencies. The modular build remains experimental. Neither build guarantees host activation or instruction adherence. See the [necessity audit](necessity-audit.md).
