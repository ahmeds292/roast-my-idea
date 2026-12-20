<p align="center">
  <img src="editions/chatgpt/assets/logo.png" width="150" alt="Roast My Idea logo">
</p>

# Roast My Idea

**Think your idea is good? Pitch it. Defend it. See if it survives.**

An open-source AI business consultancy skill for ChatGPT and Google Gemini, created by **Ahmed Suleman**. It challenges business assumptions, investigates commercial viability, and helps entrepreneurs build evidence-informed strategies.

> Brutal feedback. Better businesses.

## Download

Choose the package for your preferred AI environment. No separate server or developer-managed API key is bundled.

| Edition | Ready-to-download package | Source |
|---|---|---|
| ChatGPT (v1.3.0) | [Download ZIP](dist/roast-my-idea-chatgpt.zip?raw=true) | [Browse source](editions/chatgpt/) |
| Gemini | [Download ZIP](dist/roast-my-idea-gemini.zip?raw=true) | [Browse source](editions/gemini/) |

Use the ZIP with a client that supports the corresponding plugin or Agent Skill format. Availability and import steps depend on your host, plan, and account permissions. These downloads are source packages, not an assertion of approval by either platform. See [installation](docs/INSTALLATION.md).

## Four ways to improve a business

| Mode | What it does |
|---|---|
| Roast My Idea | Reviews financial viability, demand, competition, distribution, feasibility, execution, scalability and risk; ranks consequential weaknesses. |
| Devil's Advocate | Challenges critical unproven assumptions, asks for evidence and revises conclusions as the founder responds. |
| Optimize My Business | Identifies improvements in pricing, costs, operations, distribution and positioning; compares optimization, repositioning and pivots. |
| Commercialize My Idea | Identifies promising use cases, target buyers, revenue models and a route to first paid revenue. |

The framework considers 21 business archetypes and adapts to your venture's stage and goals. Its five-dimensional assessment covers desirability, feasibility, viability, defensibility and scalability, with separate evidence confidence.

## Try it

- "Roast my startup idea: a subscription meal service for students."
- "Act as Devil's Advocate: customers tell me they like my idea but none have paid."
- "Optimize my local bakery's margins and pricing."
- "Commercialize a working inventory forecasting prototype."
- "Build a validation plan for the highest-risk assumptions."

The skills distinguish founder-provided facts, verified research, calculations and assumptions. External research and calculation capabilities depend on the AI host.

## Repository structure

```text
editions/
  chatgpt/   # Multi-skill plugin with 10 SKILL.md files
  gemini/    # Single Agent Skill with reference playbooks
dist/        # Downloadable archives
docs/        # Installation, testing and support guidance
scripts/     # Reproducible packaging and static checks
```

## Development

Run `python scripts/build.py` to rebuild both installable archives and check package structure, manifests, relative references and expected contents. This does not run live model behavior. See [behavior test scenarios](docs/TESTING.md).

## Limitations and privacy

Roast My Idea provides decision support, not guaranteed business outcomes or professional financial, investment or legal advice. Model outputs may be incorrect. Verify financial projections, citations and market assumptions.

The source packages contain prompt instructions and reference files; they do not bundle a separate server, analytics tracker, or API credentials. The host AI service may process or retain conversations according to its own settings and terms. Avoid entering confidential business information unless you understand those settings.

## Contributing

Issues and pull requests are welcome once the repository is published. See [contributing](CONTRIBUTING.md) and the edition-specific third-party notices: [ChatGPT](editions/chatgpt/THIRD_PARTY_NOTICES.md) and [Gemini](editions/gemini/THIRD_PARTY_NOTICES.md).

## License

MIT — see [LICENSE](LICENSE). Not affiliated with or endorsed by OpenAI or Google.
