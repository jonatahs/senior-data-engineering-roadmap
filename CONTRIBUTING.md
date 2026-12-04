# Contribution and Documentation Standards

This repository is a personal learning portfolio. Each lab should be reproducible, clearly explained, and safe to share publicly.

## Recommended lab structure

Each topic folder should contain:

- `README.md`: objective, prerequisites, concepts, architecture, steps, validation, troubleshooting, conclusions, and references.
- `CHEAT-SHEET.md`: concise definitions, commands, decision rules, and interview answers.
- `src/` or `notebooks/`: code and notebooks, when applicable.
- `diagrams/`: architecture diagrams, when useful.
- `data/`: synthetic sample data only.

Do not create empty placeholder files for every possible lab. Add the lab documentation when the topic is actually studied.

## Lab checklist

- [ ] State the problem and expected outcome.
- [ ] Explain the relevant concepts.
- [ ] Include a diagram or data flow when useful.
- [ ] Document implementation steps and prerequisites.
- [ ] Include validation evidence or expected output.
- [ ] Record errors, root causes, and fixes.
- [ ] Add interview questions and concise answers.
- [ ] Cite official documentation and other references.
- [ ] Remove secrets and confidential information.

## Commit message convention

Use small, descriptive commits. Examples:

- `docs: add ADF Integration Runtime notes`
- `feat: implement metadata-driven ingestion lab`
- `fix: correct PySpark incremental load example`
- `chore: organize AWS Glue lab structure`

## Security rules

Never commit credentials, access tokens, private keys, connection strings, personal data, customer data, or confidential company material. Use synthetic data, environment variables, and secret managers. Review files before every public commit.
