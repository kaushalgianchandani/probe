![PROBE · GCM optimization](assets/probe.svg)

<p align="center"><strong>Profile · Rank · Optimize · Benchmark · Evaluate</strong></p>

## <img src="assets/probe-icon.svg" width="26" height="26" alt=""> Where did that model day go?

PROBE helps coding agents find out what slows down a **general circulation model (GCM)**. It follows one simulated day through the ocean, atmosphere or coupled system, then checks whether a proposed speedup preserves the science.

> `$probe` Find the most expensive part of the timestep and suggest one experiment. Leave the code untouched.

## From a slow run to a tested change

| Stage | Question |
|---|---|
| **P**rofile | How many wall-clock seconds does a simulated day cost? |
| **R**ank | Which routine makes the last MPI rank finish late? |
| **O**ptimize | What work can we skip without changing the answer? |
| **B**enchmark | Does the same physical simulation finish faster on the same hardware? |
| **E**valuate | Does the gain survive repeat runs, budget checks and a restart? |

The default audit stops after **Rank**. Ask for optimization to continue. Agents that support live updates show progress as they work.

## <img src="assets/probe-icon.svg" width="26" height="26" alt=""> Try it in a GCM checkout

Place this directory under the name `probe` in your agent's skills directory. If your agent lacks skill discovery, ask it to read [SKILL.md](SKILL.md).

In Codex, invoke PROBE explicitly with `$probe`. Other agents may use their own skill syntax.

| Request | What you get |
|---|---|
| `$probe` | A read-only audit and a recommended test. |
| `$probe quiet` | A short list of findings at the end. |
| `$probe optimize verbose` | One change at a time, with paired timings and reasons for each decision. Specify your compute budget first. |
| `$probe review` | A check that both runs used matching grids, physics, clocks and output. |
| `$probe resume` | The next test from your performance log. |

[Read the workflow](SKILL.md) · [Browse optimization ideas](references/optimization-checklist.md) · [Start a performance log](templates/performance-ledger.md)

<details>
<summary><strong>⏱ Check paired timings with Python</strong></summary>

The optional [calculator](scripts/benchmark.py) uses the Python 3 standard library. Supply one matched pair per row in the same unit after removing warmup. Keep the control in the first column even when it ran second.

Use the header `control,candidate` followed by two positive times per row. Run `python3 scripts/benchmark.py times.csv --unit ms` from the skill directory.

The script calculates 100 × (control − candidate) / control for each pair and reports the median. Positive values mean time saved. The median absolute deviation (MAD) measures how far individual reductions typically lie from that median. Paired samples from one run can share the same timing bias. Confirm promising gains independently and verify numerical results before adoption.

</details>

[MIT license](LICENSE)
