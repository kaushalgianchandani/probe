![PROBE · GCM optimization](assets/probe.svg)

<p align="center"><strong>Profile · Rank · Optimize · Benchmark · Evaluate</strong></p>

PROBE helps coding agents find what slows down a **general circulation model (GCM)** and test whether a faster calculation preserves the science.

## Get started

Install this folder as `probe` in your agent’s skills directory, or ask your agent to read [SKILL.md](SKILL.md). Open your model checkout and start with `$probe` in Codex. Other agents may use different syntax.

| Command | What it does |
|---|---|
| `$probe` | Find bottlenecks and recommend a test. Read-only. |
| `$probe optimize` | Test one change at a time within your compute budget. |
| **`$probe optimize verbose`** | Show each step, paired timings and reasons for accepting or rejecting a change. |
| `$probe review` | Check existing benchmark evidence. |
| `$probe resume` | Continue from the last recorded test. |
| `$probe contribute` | Check whether your optimization is already documented or discussed. Draft a [GitHub Discussion post or reply](#contributing) for you to review and share. |

Append `verbose` to any command for details or `quiet` for final findings only.

## How it works

1. **Profile** a representative run and locate the most expensive operations.
2. **Rank** experiments by expected time saved across the model, risk and effort. The default audit stops here.
3. **Optimize** one operation while preserving the physics and numerical scheme.
4. **Benchmark** correctness first, then compare paired timings on matched hardware.
5. **Evaluate** whether the gain exceeds timing noise. Report accuracy and runtime separately.

## Contributing

Have a technique another model could use? Suggest a **checklist question** for an idea or a **catalogue entry** for a reproducible result. A well-tested failure can be useful too.

Sharing is optional. If you already use a local performance log, PROBE may mark a result worth sharing there. It never asks you to contribute during a run.

**`$probe contribute`** checks the checklist, catalogue and available [GitHub Discussions](https://github.com/kaushalgianchandani/probe/discussions). It recommends skipping duplicates or drafts a topic or reply for your review.

The agent reads titles first, opens likely matches and flags incomplete searches. It sends no model data to GitHub and never posts or opens a pull request. The lookup needs a GitHub connector or authenticated GitHub CLI.

Review the draft and post only what you have permission to share. Repository members can read submissions. Maintainers select entries for the catalogue.

## Resources

- [Checklist](references/optimization-checklist.md) · Explore computational, mathematical and numerical approaches.
- [Performance log](templates/performance-ledger.md) · Copy to your model as `PROBE.md` to track tests and resume later.
- [Catalogue](references/catalogue/index.md) · Compare tested changes or use the [entry template](templates/optimization-entry.md).
- [Timing calculator](scripts/benchmark.py) · Put matched times after warmup in a CSV with the header `control,candidate`. Run `python3 scripts/benchmark.py times.csv --unit ms` for timings in milliseconds.

[MIT license](LICENSE)
