![PROBE · GCM optimization](assets/probe.svg)

<p align="center"><strong>Profile · Rank · Optimize · Benchmark · Evaluate</strong></p>

PROBE helps coding agents find what slows down a **general circulation model (GCM)** and test whether a faster calculation preserves the science. You can optimize the whole model, a calculation that spans several routines, or a single **subroutine, function, method or computational kernel**.

**[v0.2.0](https://github.com/kaushalgianchandani/probe/releases/tag/v0.2.0) · [Roadmap](#roadmap)**

## Get started

Give your coding agent this prompt.

```text
Install PROBE from https://github.com/kaushalgianchandani/probe using its INSTALL.md.
```

For a reproducible installation, add `Use release v0.2.0.` to the prompt. See the [installation guide for agents](INSTALL.md).

<details>
<summary>Install manually in Codex</summary>

For a fresh install, run

```sh
git clone https://github.com/kaushalgianchandani/probe.git ~/.agents/skills/probe
```

To update a clean checkout on `main`, run `git -C ~/.agents/skills/probe pull --ff-only`.

</details>

Open your model checkout and enter `$probe` in Codex or `/probe` in Claude Code. The first audit leaves your model unchanged. You can also ask an agent to read [SKILL.md](SKILL.md) directly.

| Command | What it does |
|---|---|
| `$probe` | Show the ranked inventory and the first test. Read-only. |
| `$probe optimize` | Batch independent tests within budget, time each separately and retest compatible winners together. |
| `$probe verify` | Test a numerical property or investigate a suspected error without changing model code. |
| `$probe history` | List past performance and numerical findings. Read-only. |
| `$probe review` | Assess whether existing benchmarks support their conclusions. |
| `$probe resume` | Check the saved inventory and continue from the next test. |
| `$probe contribute` | Check for duplicates and draft a [GitHub Discussion or reply](#contributing) for your review. |

PROBE looks at the whole model by default. To narrow an audit, optimization or history search, append a target to the command. For example, use `advect_tracer` to focus on one routine or `tracer advection` to follow the calculation across routines.

Append `verbose` to see the updated table after each decision or automated batch, or `quiet` for final results only.

## How it works

1. **Profile** a representative run. Start with the major components and follow the most promising branches down to individual operations.
2. **Rank** all credible candidates by expected wall time saved, risk and effort. Account for work that runs in parallel. The default audit stops here.
3. **Optimize** each candidate separately while preserving the physics and numerical scheme.
4. **Benchmark** correctness first, then compare paired timings on matched hardware.
5. **Evaluate** accuracy, time saved and code complexity. Test compatible winners together.

Profiling includes a quick numerical check of the expensive operation. A bitwise match can reproduce an existing bug. For a focused investigation, try `$probe verify tracer conservation`. PROBE reports the expected result, measured error, tolerance and limits of the test.

When gains flatten or timings disagree, PROBE checks where time still goes and whether the algorithm can avoid that work. It continues while a useful test fits the budget, pauses when blocked and finishes when the goal is verified or further testing is unlikely to pay off. The number of attempts does not determine when to stop.

### How does PROBE decide where to look next?

This illustrative profiling tree is inspired by ROCKE-3D. PROBE compares the major components, then follows the branch with the most promising time savings. Here it narrows the investigation to geometry reconstruction in the ocean.

![A profiling tree with the path from climate model through ocean and horizontal dynamics to geometry reconstruction highlighted in gold.](assets/profiling-tree.svg)

**Why switch branches?** Suppose the ocean and atmosphere run in parallel for 60 and 40 seconds before exchanging data. Cutting ocean time by 25 seconds brings it down to 35 seconds. The model saves **20 seconds** because the ocean now waits five seconds for the atmosphere. PROBE would investigate the atmosphere next.

### The reasoning behind PROBE

Three ideas guide the [optimization workflow](SKILL.md#1-profile).

- [Amdahl’s law](https://en.wikipedia.org/wiki/Amdahl%27s_law) helps estimate how much faster the whole model could run if one calculation speeds up and other costs stay fixed.
- [Critical path analysis](https://en.wikipedia.org/wiki/Critical_path_method) identifies which chain of dependent tasks determines when the model can advance.
- [Best-first search](https://en.wikipedia.org/wiki/Best-first_search) inspires how PROBE chooses the next branch to explore. It weighs likely time savings against the effort to investigate and revisits that choice as measurements come in.

## Tracking progress

PROBE groups experiments into a **campaign** when they share a target, starting implementation, benchmark and acceptance criteria. A campaign can span several routines and sessions. The [milestone table](templates/performance-ledger.md#campaign-milestones) tracks net lines changed and compares each retained version with both its predecessor and the original baseline when the run budget allows.

The local log also records the coding agent, AI model, reasoning effort, PROBE revision, other skills and human guidance. It includes token counts and elapsed time when available. Missing details stay unknown.

The final scorecard compares the retained changes directly with the starting implementation. It reports speedup, paired timings, code size, memory impact and numerical checks. Results remain preliminary without a matched comparison.

**`PROBE_LOG.md`** lets you or another agent resume work across sessions without repeating tests. Before suggesting a repeat, PROBE checks past results and explains why the outcome might differ.

The [profiling tree](templates/performance-ledger.md#profiling-tree) and pending tests follow the current decision at the top of the log. The tree follows the diagram above, with branches stacked vertically so long routine names wrap. The history keeps failed and inconclusive tests alongside successful ones.

You can steer the search in plain language. For example, “Focus on the ocean and defer tracer transport until restart checks pass.” PROBE skips that branch and its descendants, including on resume. Rejecting one experiment leaves other ideas on the same branch available.

PROBE uses `<model-root>/PROBE_LOG.md` by default. You can specify another path. Only an authorized optimization or verification run creates or updates the log. See the [blank template](templates/performance-ledger.md).

## Contributing

Have a technique another GCM could use? Suggest a **checklist question** for an idea or a **catalogue entry** for a reproducible result. A well-tested failure can help too!

**`$probe contribute`** checks the relevant checklist, catalogue and [GitHub Discussions](https://github.com/kaushalgianchandani/probe/discussions) for duplicates. It scans titles, reads likely matches and flags incomplete searches. If you have something new to add, it drafts a topic or reply for your review. Searching Discussions requires a GitHub connector or an authenticated GitHub CLI.

You can share one technique or a completed campaign. The draft includes only results you have cleared for sharing.

Sharing is optional. PROBE may flag a result in your existing local log without interrupting your run. It never sends model data to GitHub, posts a draft or opens a pull request. If you decide to post, share only what you have permission to disclose to repository members.

## Roadmap

We plan to use future releases to answer three questions.

- **Where does PROBE help?** Add reproducible GCM case studies across more workloads, compilers and MPI layouts, including unsuccessful optimizations.
- **Which techniques transfer?** Expand the catalogue with the conditions, verification checks and trade-offs for each technique.
- **What does the skill add?** Compare agents working with and without PROBE on the same tasks and budgets. Report scientific correctness, runtime savings and the cost of finding them.

## Resources

- [Numerical checklist](references/numerical-checklist.md) · Check physical expectations, budgets and convergence.
- [Optimization checklist](references/optimization-checklist.md) · Explore computational, mathematical and numerical approaches.
- [Performance log](templates/performance-ledger.md) · Track the baseline, pending tests and experiment history.
- [Catalogue](references/catalogue/index.md) · Compare tested changes or use the [entry template](templates/optimization-entry.md).
- [Timing calculator](scripts/benchmark.py) · Put matched times after warmup in a CSV with the header `control,candidate`. Run `python3 scripts/benchmark.py times.csv --unit ms` for timings in milliseconds.

## Acknowledgements

PROBE draws inspiration from [Ponytail](https://github.com/DietrichGebert/ponytail) and its emphasis on simplicity. It brings that philosophy to scientific computing through profiling, scientific verification and reproducible benchmarking of general circulation models.

[Citation](CITATION.cff) · [MIT license](LICENSE)
