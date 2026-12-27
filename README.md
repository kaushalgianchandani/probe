![PROBE · GCM optimization](assets/probe.svg)

<p align="center"><strong>Profile · Rank · Optimize · Benchmark · Evaluate</strong></p>

PROBE helps coding agents find what slows down a **general circulation model (GCM)** and test whether a faster calculation preserves the science.

## Get started

Install this folder as `probe` in your agent’s skills directory, or ask your agent to read [SKILL.md](SKILL.md). Open your model checkout and start with `$probe` in Codex. Other agents may use different syntax.

| Command | What it does |
|---|---|
| `$probe` | Identify bottlenecks and recommend a test. Read-only. |
| `$probe optimize` | Test one optimization at a time within your compute budget. |
| `$probe review` | Evaluate existing benchmark evidence. |
| `$probe resume` | Continue from the last recorded test. |
| `$probe contribute` | Check for duplicates and draft a [GitHub Discussion or reply](#contributing) for your review. |

Append `verbose` for step-by-step progress or `quiet` for final results only.

## How it works

1. **Profile** a representative run and locate the most expensive operations.
2. **Rank** experiments by expected time saved across the model, risk and effort. The default audit stops here.
3. **Optimize** one operation while preserving the physics and numerical scheme.
4. **Benchmark** correctness first, then compare paired timings on matched hardware.
5. **Evaluate** whether the gain exceeds timing noise. Report accuracy and runtime separately.

## Contributing

Have a technique another GCM could use? Suggest a **checklist question** for an idea or a **catalogue entry** for a reproducible result. A well-tested failure can help too!

**`$probe contribute`** checks the checklist, catalogue and [GitHub Discussions](https://github.com/kaushalgianchandani/probe/discussions) for duplicates. It scans titles, reads likely matches and flags incomplete searches. If you have something new to add, it drafts a topic or reply for your review. Searching Discussions requires a GitHub connector or an authenticated GitHub CLI.

Sharing is optional. PROBE may flag a result in your existing local log without interrupting your run. It never sends model data to GitHub, posts a draft or opens a pull request. If you decide to post, share only what you have permission to disclose to repository members. Maintainers select catalogue entries.

## Resources

- [Checklist](references/optimization-checklist.md) · Explore computational, mathematical and numerical approaches.
- [Performance log](templates/performance-ledger.md) · Copy to your model as `PROBE.md` to track tests and resume later.
- [Catalogue](references/catalogue/index.md) · Compare tested changes or use the [entry template](templates/optimization-entry.md).
- [Timing calculator](scripts/benchmark.py) · Put matched times after warmup in a CSV with the header `control,candidate`. Run `python3 scripts/benchmark.py times.csv --unit ms` for timings in milliseconds.

[MIT license](LICENSE)
