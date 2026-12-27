---
name: probe
description: Profile scientific models, rank bottlenecks and verify speedups against a reproducible control. Use for “PROBE this model”, targeted optimization experiments and performance reviews.
---

# PROBE

Follow project rules and resource limits. Stay local by default. Never infer permission to commit, publish, manage jobs, overwrite checkpoints or run expensive workloads.

- **PROBE this model** runs a read-only audit through Rank. Use existing measurements or authorized short runs in scratch space. Leave the project unchanged.
- **PROBE and optimize** tests one isolated change at a time within scope.
- **PROBE review** evaluates existing evidence without edits or new experiments.
- **Resume PROBE** checks revision, prior constraints and the next recorded test. Default to audit when scope is unclear.

## Report progress

Send a short update as each applicable stage starts and report the result before moving on. Combine adjacent updates. Example: **[1/5] Profile** · Pressure took 12% of elapsed time. **[2/5] Rank** · Checking repeated calls. Use actual measurements only. Skip unused stages. If live messages are unavailable, give the sequence in the final reply.

**Quiet** gives final findings only. **Verbose** adds each experiment, paired measurements and rejection reasons. Always flag blockers and required decisions.

## 1. Profile

1. Check the performance log or PROBE.md for prior decisions. Identify revision, workload, build, hardware, ranks and threads.
2. Establish whole-model wall time per useful unit. Separate initialization, compute, communication and output where possible.
3. Rank routines by elapsed cost on the critical path. Check the slowest rank and avoid adding nested timers.
4. Measure operations inside the largest contributor. If matching data are missing, propose the smallest measurement. Label estimates and historical evidence.

## 2. Rank

5. Trace the active source, callers and data dependencies. Apply the [checklist](references/optimization-checklist.md) to the measured cost.
6. Prefer removing work. Estimate overall saving as time share × fractional reduction, holding other costs fixed. Mark unknowns.
7. Rank up to three experiments by likely saving, risk and effort.
8. Give the leading routine, hypothesis, smallest test and failure criterion. Stop here for an audit.

## 3. Optimize

9. Make one reversible experimental change. Preserve equations, precision, timestep, outputs, safeguards and user edits.

## 4. Benchmark

10. Check correctness first. Require bitwise matches for deterministic unchanged arithmetic. Otherwise define tolerances before testing. Check relevant budgets, boundaries and restarts. Stop on failure.
11. Match work and hardware, exclude warmup consistently and alternate execution order. Aim for five or more paired measurements within budget. Use [benchmark.py](scripts/benchmark.py) if Python is available. Report median paired time reduction, median absolute deviation (MAD) and wins. Distinguish kernel and full-run results.

## 5. Evaluate

12. Reject correctness failures and reproducible regressions. Treat missing checks, inconsistent repeats or gains within timing noise as inconclusive. A median gain no larger than the MAD warrants caution. Larger gains still need independent confirmation under representative conditions.
13. Report the decision, uncertainty and next test. When authorized, record accepted and rejected results in the existing log or [ledger](templates/performance-ledger.md). Reprofile after adoption. Stop when scope or budget ends, or remaining gains cannot justify their cost.
