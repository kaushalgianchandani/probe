![PROBE · GCM optimization](assets/probe.svg)

<p align="center"><strong>Profile · Rank · Optimize · Benchmark · Evaluate</strong></p>

PROBE is a workflow for optimizing **general circulation models (GCMs)**. The [agent skill](SKILL.md) guides a coding agent through the same steps you can follow by hand.

> `$probe` Find the most expensive part of the timestep and suggest one experiment. Leave the code untouched.

## <img src="assets/probe-icon.svg" width="26" height="26" alt=""> The workflow

| Stage | What to do | Result |
|---|---|---|
| **P**rofile | Time a representative run, then measure operations inside its most expensive routines. | Baseline cost per simulated day and a breakdown of runtime |
| **R**ank | Use the [checklist](references/optimization-checklist.md) to estimate whole-model savings, risk and effort. | Prioritized experiments and the smallest useful test |
| **O**ptimize | Change one operation while preserving the numerical scheme and physical settings. | A reversible experimental patch |
| **B**enchmark | Check correctness, then time the control and candidate on matched hardware. | Numerical differences and paired timings |
| **E**valuate | Compare the gain with timing variability and review the scientific checks. | A recommendation with evidence and a next step |

```text
Profile → Rank → Optimize → Benchmark → Evaluate
                                           │
             ┌─────────────────────────────┘
             ├─ Adopted      → Profile again
             ├─ Rejected     → Next candidate
             └─ Inconclusive → Repeat or defer
```

The default audit stops after **Rank**. Ask for optimization to continue. After adopting a change, profile the updated baseline before ranking the next experiments. Stop when the remaining savings no longer justify the work.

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

## Share a strategy, keep a record

The [optimization checklist](references/optimization-checklist.md) collects techniques that GCM developers can use across models. Choose an approach based on the symptom.

| Approach | Example question |
|---|---|
| [Computational](references/optimization-checklist.md#computational) | Are neighboring ranks exchanging a field that has not changed? |
| [Mathematical](references/optimization-checklist.md#mathematical) | Can a physical bound simplify a costly inverse calculation? |
| [Numerical](references/optimization-checklist.md#numerical) | Does rounding in a column sum explain a local conservation error? |

To contribute a technique, describe when it applies, the smallest experiment, what can go wrong and how to verify the result.

The [optimization catalogue](references/catalogue/index.md) connects measured results to the grid, kernel, memory layout and communication routines that made them possible. Use the [entry template](templates/optimization-entry.md) to document a transferable result, including a rejected experiment. Keep private results outside the shared repository.

Keep completed checks and measurements in your model’s performance log. If you need one, copy the [ledger template](templates/performance-ledger.md) into the model repository as `PROBE.md`. Record rejected and inconclusive tests so the next investigation can pick up where you left off.

<details>
<summary><strong>⏱ Check paired timings with Python</strong></summary>

The optional [calculator](scripts/benchmark.py) uses the Python 3 standard library. Supply one matched pair per row in the same unit after removing warmup. Keep the control in the first column even when it ran second.

Use the header `control,candidate` followed by two positive times per row. Run `python3 scripts/benchmark.py times.csv --unit ms` from the skill directory.

The script calculates 100 × (control − candidate) / control for each pair and reports the median. Positive values mean time saved. The median absolute deviation (MAD) measures how far individual reductions typically lie from that median. Paired samples from one run can share the same timing bias. Confirm promising gains independently and verify numerical results before adoption.

</details>

[MIT license](LICENSE)
