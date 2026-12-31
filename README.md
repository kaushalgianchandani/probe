![PROBE · GCM optimization](assets/probe.svg)

<p align="center"><strong>Profile · Rank · Optimize · Benchmark · Evaluate</strong></p>

PROBE is an open-source AI agent skill for optimizing **general circulation models (GCMs)**. It helps you find bottlenecks, test whether faster code preserves the science and track what you’ve already tried.

[**v0.3.0**](https://github.com/kaushalgianchandani/probe/releases/tag/v0.3.0) · [Roadmap](#roadmap) · [Contribute](#contributing)

**New in v0.3.0** · [Download the interactive example](https://github.com/kaushalgianchandani/probe/releases/download/v0.3.0/PROBE-demo.html) and open it in a browser. Expand a branch to see what was tried and why. The [example data](examples/PROBE-demo.md) are fictional.

## Get started

Give your coding agent this prompt.

```text
Install PROBE from https://github.com/kaushalgianchandani/probe using its INSTALL.md.
```

Open your model directory and enter `$probe` in Codex or `/probe` in Claude Code. The first audit leaves your model unchanged.

<details>
<summary>Manual installation and reproducible versions</summary>

For a reproducible installation, add `Use release v0.3.0.` to the prompt. See the [installation guide for agents](INSTALL.md).

**Manual installation in Codex**

For a fresh install, run

```sh
git clone https://github.com/kaushalgianchandani/probe.git ~/.agents/skills/probe
```

To update a clean checkout on `main`, run `git -C ~/.agents/skills/probe pull --ff-only`.

</details>

## Commands

| Command | What it does |
|---|---|
| `$probe` | Profile and rank opportunities. Read-only. |
| `$probe optimize` | Implement and benchmark improvements. |
| `$probe verify` | Check a numerical property or investigate a suspected error. |
| `$probe history` | Review past experiments. |
| `$probe visualize` | Build an interactive tree from your existing log. |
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

PROBE traces runtime from model components down to individual operations. It ranks potential changes by likely time saved, risk and effort.

![The highlighted path leads from the climate model through ocean and horizontal dynamics to geometry reconstruction.](assets/profiling-tree.svg)

*Illustrative profiling tree inspired by [ROCKE-3D](https://simplex.giss.nasa.gov/gcm/ROCKE-3D/).*

In optimize mode, PROBE tests each change separately, checks scientific consistency and compares paired timings against an unchanged control. It then tests compatible improvements together.

### How does PROBE decide where to look next?

Three established concepts guide the [optimization workflow](SKILL.md#1-profile).

- [Amdahl’s law](https://en.wikipedia.org/wiki/Amdahl%27s_law) helps estimate the overall benefit of speeding up one calculation.
- [Critical path analysis](https://en.wikipedia.org/wiki/Critical_path_method) identifies which tasks determine when the model can advance.
- [Best-first search](https://en.wikipedia.org/wiki/Best-first_search) guides which branch to explore next as measurements come in.

<details>
<summary>Worked example — How the bottleneck shifts between ocean and atmosphere</summary>

Suppose the ocean and atmosphere run in parallel for 60 and 40 seconds before exchanging data. Cutting ocean time by 25 seconds saves **20 seconds** overall. The ocean now waits five seconds for the atmosphere, so PROBE would investigate the atmosphere next.

</details>

## What to expect

An illustrative optimization session might look like this.

```text
PROBE [3/5] Optimize
Target     Ocean dynamics

 ID   Candidate                      Status
 A1   Reuse existing calculations    ✓ Retained
 A2   Remove a temporary array       × Rejected
 A3   Check repeated halo exchanges  ● Active
 A4   Improve solver initialization  ○ Queued
```

**PROBE remembers what you’ve tried.** It uses `PROBE_LOG.md` in your model directory to resume across sessions, including failed and inconclusive experiments. Only authorized optimization or verification runs update the log.

When an authorized campaign pauses or ends with an updated log, your agent also generates `PROBE_LOG.html` locally with Python 3.9+. Select a trial to reveal its rationale or follow the underlined ID to the evidence. The HTML contains the **entire log**. Keep it private and untracked. Append `no HTML` to skip generation.

Steer the search in plain language. Try “Focus on the ocean and defer tracer transport until restart checks pass.”

<details>
<summary><strong>What does PROBE record?</strong></summary>

- The current decision, [profiling tree](templates/performance-ledger.md#profiling-tree) and pending tests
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
