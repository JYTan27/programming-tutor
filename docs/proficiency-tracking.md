# Optional proficiency tracking

Tracking is optional and must not block tutoring. Each learner controls a private native Google Sheet; do not share or reuse someone else's record.

## Setup options

- Connect an existing native Google Sheet with the schema below.
- Authorize creation of a new sheet if the available Google Drive / Sheets tools support it.
- Continue without persistent tracking.

If automatic creation is unavailable, create a blank native spreadsheet manually at Google Sheets. Name it `Programming_Tutor_Proficiency` (or choose your own title), create the following two tabs and place the headers in row 1. Freeze row 1 if desired. Leave data rows empty until genuine evidence is collected.

### Proficiency Profile

| Domain | Topic | Proficiency | Demonstrated knowledge | Knowledge gaps | Independence | Last assessed |
| --- | --- | --- | --- | --- | --- | --- |

### Learning History

| Date | Domain | Topic | Previous proficiency | Updated proficiency | Evidence |
| --- | --- | --- | --- | --- | --- |

Use the learner's local date, formatted `YYYY-MM-DD`. Domain + Topic is the logical unique key for the current profile. History is append-only.

## Assessment levels

Proficiency: Not assessed, Beginner, Developing, Intermediate, Advanced, Expert.

Independence: Not assessed, Full assistance, Guided, Minor hints, Independent.

Levels are provisional and topic-specific. Demonstrated behaviour, not mere completion or anticipated performance, supports assessments.

## Permissions and persistence

Provide your spreadsheet URL privately to the tutor or save it in your personal Project configuration. Verify native Sheets metadata and the two header rows before use. Use available permission information and legitimate authorized writes to verify write access; reading alone does not prove writing is supported.

Routine evidence-backed observations may be updated at meaningful milestones where permissions allow. Significant or uncertain level changes require confirmation. The tutor should verify successful writes and notify the learner. If tools are unavailable, continue tutoring and offer proposed updates without claiming they were saved.

Never include real proficiency records or personal spreadsheet references in repository commits, issues, examples or releases.
