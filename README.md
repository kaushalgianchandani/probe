![PROBE for GCM optimization. Profile, rank, optimize, benchmark and evaluate, then reassess priorities across branches.](assets/probe.svg)

PROBE is an open-source AI agent skill for optimizing **general circulation models (GCMs)**. It helps you find bottlenecks, measure how much time a change saves and check that the science holds up.

[**Latest release · v0.5.0**](https://github.com/kaushalgianchandani/probe/releases/tag/v0.5.0) · [Roadmap](#roadmap) · [Contribute](#contributing)

## Get started

Give your coding agent this prompt.

```text
Install PROBE from https://github.com/kaushalgianchandani/probe using its INSTALL.md.
```

From your model directory, enter `$probe` in Codex or `/probe` in Claude Code. The first audit ranks opportunities and leaves your model unchanged.

<details>
<summary>Manual installation and reproducible versions</summary>

For a reproducible installation, add `Use release v0.5.0.` to the prompt. See the [installation guide for agents](INSTALL.md).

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
| `$probe visualize` | Open an offline report or add `--watch` to follow the campaign locally. |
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

PROBE follows calls from the whole model down to individual operations. It checks each path against the source and uses measured timings to decide where to look closer.

![The highlighted path leads from the climate model through ocean and horizontal dynamics to geometry reconstruction.](assets/profiling-tree.svg)

*Illustrative profiling tree inspired by [ROCKE-3D](https://simplex.giss.nasa.gov/gcm/ROCKE-3D/).*

### How does PROBE decide where to look next?

The agent uses [best-first search](https://en.wikipedia.org/wiki/Best-first_search) to compare promising branches across the tree. After each test, it revisits three questions.

| Question | How PROBE answers it |
|---|---|
| How much time could we save? | [Amdahl’s law](https://en.wikipedia.org/wiki/Amdahl%27s_law) relates a faster calculation to the time saved across the whole model. |
| Would the model finish sooner? | [Critical path analysis](https://en.wikipedia.org/wiki/Critical_path_method) identifies which tasks hold up the next step when work overlaps. |
| Which change should we test first? | [Pareto dominance](https://en.wikipedia.org/wiki/Pareto_efficiency) favors greater savings for the same effort, or less effort for the same savings. When each option has an advantage, both stay in consideration. |

In [optimize mode](SKILL.md#3-optimize), PROBE tests each change separately against an unchanged control. It compares paired timings and checks scientific consistency before combining compatible improvements.

## Explore your results

Select **Execution** to follow measured calls. Overlapping costs such as MPI waiting appear separately. Choose **All entries** to see the experiments attached to each branch, **Proposed** for ranked ideas or **Open** for pending decisions.

To try the current viewer, run `python3 scripts/visualize.py examples/PROBE-demo.md` from the repository and open `examples/PROBE-demo.html`. The [fictional data](examples/PROBE-demo.md) also power the [earlier v0.5.0 demo](https://github.com/kaushalgianchandani/probe/releases/download/v0.5.0/PROBE-demo.html), which predates the Execution view.

**PROBE remembers what you’ve tried.** Authorized optimization and verification runs update `PROBE_LOG.md` in your model directory. The agent can resume from that record across sessions, including failed and inconclusive experiments.

**Follow a campaign** with `$probe visualize --watch`. Open the private local link the agent prints. Select a stage to review its notes. Turn off **Follow active test** to keep reading a branch while the investigation continues. The view reflects saved log updates and cannot control the agent.

To run the viewer yourself, use `python3 scripts/visualize.py /path/to/PROBE_LOG.md --watch` from this repository. Stop the viewer with Ctrl+C. Keep the link private. It exposes the full log on this machine.

When a campaign pauses or ends with an updated log, the agent also generates `PROBE_LOG.html` locally with Python 3.9+. The offline report contains the **entire log**. Keep it private and untracked. Append `no HTML` to skip generation.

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
