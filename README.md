![PROBE · GCM optimization](assets/probe.svg)

**Profile · Rank · Optimize · Benchmark · Evaluate**

Ask your coding agent **“PROBE this model.”** The default audit identifies the most expensive work and recommends an experiment. It leaves the project unchanged.

Place this directory under the name `probe` in your agent's skills directory. If your agent lacks skill discovery, ask it to read [SKILL.md](SKILL.md).

## Watch the investigation

The agent reports each active stage as it works when the host supports live messages. Otherwise it summarizes the steps at the end. An audit stops after Rank.

These are prompts to your agent.

- **PROBE quiet** · Give me the final findings only.
- **PROBE and optimize verbose** · Test the leading candidate locally on four cores. Show individual timings and record the decision in PROBE.md.
- **PROBE review** · Does this benchmark justify adoption?
- **Resume PROBE** · Read PROBE.md and check the next candidate.

See the [optimization checklist](references/optimization-checklist.md) and [performance ledger](templates/performance-ledger.md).

## Check paired timings

The optional [calculator](scripts/benchmark.py) uses the Python 3 standard library. Supply one matched pair per row in the same unit after removing warmup. Keep the control in the first column even when it ran second.

Use the header `control,candidate` followed by two positive times per row. Run `python3 scripts/benchmark.py times.csv --unit ms` from the skill directory.

The script calculates 100 × (control − candidate) / control for each pair and reports the median. Positive values mean time saved. The median absolute deviation (MAD) measures how far individual reductions typically lie from that median. Paired samples from one run can share the same timing bias. Confirm promising gains independently and verify numerical results before adoption.

[MIT license](LICENSE)
