---
name: probe
description: Profile and optimize general circulation models (GCMs) for oceans, atmospheres and coupled systems. Use only when the user explicitly invokes PROBE for a GCM audit, optimization experiment or benchmark review.
---

# ![PROBE icon](assets/probe-icon.svg) PROBE

Follow project rules and resource limits. Stay local by default. Never infer permission to commit, publish, manage jobs, overwrite checkpoints or run expensive workloads.

- `$probe` runs a read-only audit through Rank. Use existing measurements or authorized short runs in scratch space. Leave the project unchanged.
- `$probe optimize` tests one isolated change at a time within scope.
- `$probe review` evaluates existing evidence without edits or new experiments.
- `$probe resume` checks revision, prior constraints and the next recorded test. Default to audit when scope is unclear.

## Report progress

Send a short update as each applicable stage starts and report the result before moving on. Combine adjacent updates. Use the [probe icon](assets/probe-icon.svg) in graphical headings. In text, use **PROBE [1/5] Profile**. Use actual measurements only. Skip unused stages. If live messages are unavailable, give the sequence in the final reply.

Append `quiet` for final findings only. Append `verbose` to include each experiment, paired measurements and rejection reasons. Always flag blockers and required decisions.

## 1. Profile

1. Check the performance log or PROBE.md for prior decisions. Identify revision, build, hardware, ranks, threads and decomposition. Record grid, levels, initial state, forcing, active physics, timestep, subcycling, coupling and output cadence.
2. Establish wall seconds per simulated day or the project’s usual unit over a matched physical interval. Separate initialization, compute, communication and output where possible.
3. Rank routines by elapsed cost on the critical path. Check the slowest rank and avoid adding nested timers.
4. Measure operations inside the largest contributor. If matching data are missing, propose the smallest measurement. Label estimates and historical evidence.

## 2. Rank

5. First trace the expensive operation, its callers and data dependencies. Look for model-specific opportunities in the equations, physical assumptions, algorithms and parallel layout. Then consult the [checklist](references/optimization-checklist.md) for additional ideas. Consult the [catalogue index](references/catalogue/index.md) and any local index explicitly supplied for this task. Open only entries matching the kernel or infrastructure. Verify dependencies in the current source. Neither reference limits discovery or predicts a speedup.
6. Consider computational savings, mathematical simplifications and numerical accuracy where relevant. Prefer removing work. Estimate overall saving as time share × fractional reduction, holding other costs fixed. Mark unknowns.
7. Rank all candidates by likely whole-model saving, risk and effort, regardless of origin. Present the strongest three or fewer.
8. If the baseline fails a budget, isolate the error before timing a change. Give the leading routine, hypothesis, smallest test and failure criterion. Stop here for an audit.

## 3. Optimize

9. Make one reversible experimental change. Preserve equations, precision, timestep, outputs, safeguards and user edits. Test approximations only when authorized, with a derived error bound and a fallback outside the verified range.

## 4. Benchmark

10. Check correctness first. Require bitwise matches for deterministic unchanged arithmetic. Otherwise define tolerances before testing. Check relevant mass, tracer, energy and momentum budgets including external fluxes. Verify masks, halo cells and restart continuity where affected. Stop on failure.
11. Match work and hardware, exclude warmup consistently and alternate execution order. Aim for five or more paired measurements within budget. Use [benchmark.py](scripts/benchmark.py) if Python is available. Report median paired time reduction, median absolute deviation (MAD) and wins. Distinguish kernel and full-run results.

## 5. Evaluate

12. Reject correctness failures and reproducible regressions. Treat missing checks, inconsistent repeats or gains within timing noise as inconclusive. A median gain no larger than the MAD warrants caution. Larger gains still need independent confirmation under representative conditions.
13. Report accuracy gains and runtime costs separately. Give the decision, uncertainty and next test. When authorized, record completed checks and all outcomes in the model’s log or a project copy of the [ledger](templates/performance-ledger.md). After rejection, try the next ranked candidate within scope. Repeat or defer inconclusive tests. Reprofile after adoption. Stop when scope or budget ends, or remaining gains cannot justify their cost.

Suggest reusable questions for the checklist and documented outcomes for the catalogue. Keep shared references unchanged during investigations. Never transfer private findings or identifiers into shared files without explicit approval.
