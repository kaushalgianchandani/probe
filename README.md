![PROBE · GCM optimization](assets/probe.svg)

<p align="center"><strong>Profile · Rank · Optimize · Benchmark · Evaluate</strong></p>

PROBE is an open-source AI agent skill for optimizing **general circulation models (GCMs)**. It helps you find bottlenecks, test whether faster code preserves the science and track what you’ve already tried.

[**Latest release · v0.4.1**](https://github.com/kaushalgianchandani/probe/releases/tag/v0.4.1) · [Roadmap](#roadmap) · [Contribute](#contributing)

[Download the interactive demo](https://github.com/kaushalgianchandani/probe/releases/download/v0.4.1/PROBE-demo.html) and open it in a browser. Switch profiles to compare branch timings, then select **Proposed** to explore ranked ideas. The [example data](examples/PROBE-demo.md) are fictional.

## Get started

Give your coding agent this prompt.

```text
Install PROBE from https://github.com/kaushalgianchandani/probe using its INSTALL.md.
```

Open your model directory and enter `$probe` in Codex or `/probe` in Claude Code. The first audit leaves your model unchanged.

<details>
<summary>Manual installation and reproducible versions</summary>

For a reproducible installation, add `Use release v0.4.1.` to the prompt. See the [installation guide for agents](INSTALL.md).

**Manual installation in Codex**

For a fresh install, run

```sh
git clone https://github.com/kaushalgianchandani/probe.git ~/.agents/skills/probe
```

To update a clean checkout on `main`, run `git -C ~/.agents/skills/probe pull --ff-only`.

To rebuild the demo, run `python3 scripts/visualize.py examples/PROBE-demo.md` from the repository root and open `examples/PROBE-demo.html`.

</details>

## Commands

| Command | What it does |
|---|---|
| `$probe` | Profile and rank opportunities. Read-only. |
| `$probe optimize` | Implement and benchmark improvements. |
| `$probe verify` | Check a numerical property or investigate a suspected error. |
| `$probe history` | Review past experiments. |
| `$probe visualize` | Show recorded timings, priorities and decisions from your log. |
| `$probe review` | Evaluate existing evidence. |
| `$probe resume` | Continue a saved investigation. |
| `$probe contribute` | Draft a contribution for your review. |

Start with the whole model or specify a subroutine, function or calculation.

```text
$probe advect_tracer
$probe optimize tracer advection
$probe verify mass conservation
```

Append `verbose` for step-by-step reporting or `quiet` for final results only.

## How it works

PROBE follows calls from model components down to individual operations and checks the paths against the source. It compares likely wall time saved with the effort to implement and verify each change.

![The highlighted path leads from the climate model through ocean and horizontal dynamics to geometry reconstruction.](assets/profiling-tree.svg)

*Illustrative profiling tree inspired by [ROCKE-3D](https://simplex.giss.nasa.gov/gcm/ROCKE-3D/).*

In optimize mode, PROBE tests each change separately, checks scientific consistency and compares paired timings against an unchanged control. It then tests compatible improvements together.

### How does PROBE decide where to look next?

[Best-first search](https://en.wikipedia.org/wiki/Best-first_search) guides the [optimization workflow](SKILL.md#1-profile). After each test, the agent compares promising branches across the whole tree. A result in the ocean can move the atmosphere to the top of the list.

```mermaid
flowchart LR
    A["Explore a branch"] --> B["Estimate wall time saved"]
    B --> C["Rank by savings and effort"]
    C --> D["Test and verify"]
    D -->|"Update the profile and reconsider all branches"| A
```

- [Amdahl’s law](https://en.wikipedia.org/wiki/Amdahl%27s_law) helps estimate the overall benefit of speeding up one calculation.
- [Critical path analysis](https://en.wikipedia.org/wiki/Critical_path_method) identifies which tasks determine when the model can advance.
- [Pareto dominance](https://en.wikipedia.org/wiki/Pareto_efficiency) gives priority to a change that saves more time for the same or less effort, or saves the same time for less effort.

<details>
<summary>Worked example — Choosing what to optimize next</summary>

Suppose the ocean and atmosphere run in parallel for 60 and 40 seconds before exchanging data. Cutting ocean time by 25 seconds saves **20 seconds** overall. The ocean now waits five seconds for the atmosphere, so PROBE would investigate the atmosphere next.

In a separate example, three changes could save 28, 65 and 18 seconds per model day. The 28-second and 18-second changes both take low effort, so the larger saving takes priority. The 65-second change takes medium effort. PROBE considers it alongside the 28-second change because each has an advantage.

</details>

## What to expect

The [example session](examples/PROBE-demo.md) ranks two untested ideas in the ocean branch. The ocean takes 60 of the 100 seconds per model day. Geometry reconstruction accounts for 20 seconds of that total.

```text
PROBE [2/5] Rank
Example climate model                       Runtime (% of total)
└── Ocean                                         01:00 (60.0%)
    ├── Horizontal dynamics                     35.00 s (35.0%)
    │   └── Geometry reconstruction             20.00 s (20.0%)
    │       └── #1  O4  Reuse unchanged layer thickness
    ├── Vertical mixing                          6.00 s  (6.0%)
    │   └── #2  O5  Check for temporary arrays
    └── Tracer transport · 1 Open               14.00 s (14.0%)
```

The first check is whether the layer boundaries move between calls. A benchmark will tell you how much of those 20 seconds you can save.

**PROBE remembers what you’ve tried.** It uses `PROBE_LOG.md` in your model directory to resume across sessions, including failed and inconclusive experiments. Only authorized optimization or verification runs update the log.

When an authorized campaign pauses or ends with an updated log, your agent also generates `PROBE_LOG.html` locally with Python 3.9+. Choose **Proposed** for ranked ideas or **Open** for decisions awaiting review. Expand a row for its rationale or follow the underlined ID to the evidence. Switching profiles updates timings while keeping priorities fixed.

The PROBE logo links to GitHub. The offline HTML contains the **entire log**. Keep it private and untracked. Append `no HTML` to skip generation.

Steer the search in plain language. Try “Focus on the ocean and defer tracer transport until restart checks pass.”

<details>
<summary><strong>What does PROBE record?</strong></summary>

- The current decision, [profiling tree](templates/performance-ledger.md#profiling-tree), [measured profiles](templates/performance-ledger.md#runtime-profiles) and pending tests
- Baseline configuration, experiment history and [campaign milestones](templates/performance-ledger.md#campaign-milestones)
- Paired timings, variability and time saved
- Scientific checks, numerical discrepancies and maintenance trade-offs
- Agent, model, reasoning effort and resource usage when available

[View the performance log template](templates/performance-ledger.md)

</details>

## Contributing

Have a technique another GCM could use? Suggest a checklist question or a [catalogue entry](templates/optimization-entry.md). Well-tested failures are valuable too!

`$probe contribute` checks the checklist, catalogue and available [GitHub Discussions](https://github.com/kaushalgianchandani/probe/discussions) for duplicates before drafting a topic or reply. Searching Discussions requires a GitHub connector or authenticated GitHub CLI.

PROBE never sends model data to GitHub or posts on your behalf. Review the draft and share only what you have permission to publish.

## Roadmap

- Reproducible case studies across GCMs, compilers and MPI layouts.
- A growing catalogue of transferable optimization techniques.
- Controlled comparisons of agents with and without PROBE.

## Resources

- [Optimization checklist](references/optimization-checklist.md)
- [Numerical checklist](references/numerical-checklist.md)
- [Optimization catalogue](references/catalogue/index.md)
- [Timing calculator](scripts/benchmark.py)
- [Agent instructions](SKILL.md)

## Acknowledgements

PROBE draws inspiration from [Ponytail](https://github.com/DietrichGebert/ponytail) and its emphasis on simplicity.

[Citation](CITATION.cff) · [MIT license](LICENSE)
