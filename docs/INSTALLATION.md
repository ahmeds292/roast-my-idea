# Installation

1. Choose the edition from the root README.
2. Download its installable ZIP (not the GitHub repository's full source ZIP).
3. In an AI client that supports the edition's package format, use its plugin/skill import or development installation workflow. Do not assume every chat account exposes these features. Consult the host's current documentation for the exact workflow.
4. Start with one of the example prompts in the README.

## ChatGPT
The package contains `plugin.json`, the compatibility manifest, ten skills and their reference files. The included ZIP is a portable source/development package, not a published directory listing.

## Gemini
The ZIP has a root `SKILL.md` and reference playbooks. Use a Gemini environment that supports Agent Skill imports. If your client needs a skill directory rather than a ZIP, extract it into the location described by that client's documentation.

If the host lacks skill support, don't treat a failed import as a working installation. The Markdown sources are still available for inspection and adaptation to supported environments.
