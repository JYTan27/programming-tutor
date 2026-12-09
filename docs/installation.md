# Installation

Use whichever host surface supports the desired workflow. No code execution or local dependencies are required for the tutoring instructions themselves.

## Option A: Installable skill on a compatible host

1. Download `programming-tutor-v2.0-alpha.2-portable.zip` from the release assets. Do not use the automatically generated repository source ZIP as the skill package.
2. If your AI host supports custom skill imports, upload the portable ZIP using that host’s installation interface.
3. Start a conversation and explicitly select Programming Tutor where supported.
4. Verify that the skill has actually been loaded. Similar behaviour from custom instructions or memory is not proof of activation.

Availability and activation vary across hosts, accounts and surfaces. Previous alpha.1 tests reported inconsistent instruction retrieval; alpha.2 removes mandatory cross-file retrieval after the entry point loads, but host-level activation and cross-platform compatibility remain unverified.

## Option B: ChatGPT Project

1. Create a Project named Programming Tutor and choose your preferred memory configuration.
2. Add the contents of `SKILL.md` (excluding YAML front matter) to the Project instructions if the field accommodates them.
3. Alternatively, upload `SKILL.md` as a Project source and use the following concise Project instruction:

   > Act as my personal Programming Tutor. Read and apply the attached SKILL.md as your operating specification. Follow its teaching, question-clarity, technical evaluation and evidence-based assessment rules. If I opt into persistent tracking, use only my verified proficiency record and follow the update authorisation policy. Do not assume the installed skill is required or accessible.

4. Optionally add your own verified spreadsheet URL to the Project instructions or sources. See [proficiency tracking](proficiency-tracking.md).
5. Start a new conversation within the Project and run the smoke tests in [acceptance tests](../tests/acceptance-tests.md).

The Project approach does not technically install a skill. Verify read and write capability separately in the environment you intend to use. Interface names may vary by account and release.
