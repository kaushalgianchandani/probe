# PROBE log

Keep this file at `<model-root>/PROBE_LOG.md`. Leave the installed template blank.

## Current decision

- **Scope and baseline** — Target, baseline ID and remaining budget
- **Decision** — What the evidence supports and what remains uncertain
- **Next test** — ID, command, stopping criterion and any blocker. Include a job or session ID for a running test.

[Profiling tree](#profiling-tree) · [Inventory](#inventory) · [Campaigns](#campaigns) · [History](#experiment-history) · [Baselines](#baselines) · [Evidence](#evidence)

## Profiling tree

Use a nested list so long routine names wrap. Start with **Climate model** and include only components in scope. For a standalone or focused run, label the scope at the root. Give the baseline, timing interval and units once. Mark overlapping costs, unknowns and limits on savings. Link each target to its next measurement or inventory ID.

Replace this illustration with the actual branches. Keep the reason for each closure and the condition for resuming deferred work.

- Climate model
  - Atmosphere — Open
  - Ocean
    - Horizontal dynamics
      - Geometry reconstruction — **Active** · compare reconstruction calls
      - Pressure gradients — Open
      - Momentum advection — Closed · user excluded this calculation
    - Tracer transport — Deferred · until restart checks pass

## Inventory

| Rank | ID | Kind | Target | Proposed test | Expected impact | Status |
|---|---|---|---|---|---|---|

Use Performance or Numerical for Kind. Use Pending, Queued, **Active**, Paused or Deferred for Status. Mark the planned batch Queued. Time one test at a time. Record a result or deferral reason for each ID. Preserve IDs when reranking. Give retests and combinations new IDs and link their predecessors.

## Campaigns

| ID | Target and original baseline | Benchmark and acceptance criteria | Experiment IDs | Final speedup | Net production lines | Status and evidence |
|---|---|---|---|---|---|---|

Keep one row per campaign. At close, summarize the candidates investigated and their disposition (retained, reverted, rejected, inconclusive or deferred) using history and inventory IDs. Distinguish retests from new candidates. Link the campaign scorecard and list the experiment IDs or use a shared prefix. Preserve existing IDs. Mark unmatched results preliminary and use unknown for unmeasured values.

## Campaign provenance

Record one row per session or change of setup. Link the baseline for the scientific model revision and local edits. Use the exact AI model identifier and reasoning setting when available. For PROBE, prefer the installed commit and note local modifications, otherwise give the version.

| Campaign / experiment range | Baseline ID | Agent and version | AI model | Reasoning effort | PROBE revision | Other skills used | Tokens | Elapsed time | Human interventions |
|---|---|---|---|---|---|---|---|---|---|

Identify user-reported settings. Give the interval and source for usage totals. Do not add overlapping counters or attribute whole-session totals to individual tests. Summarize changes in direction or technical guidance without copying prompts. Use unknown for missing data.

## Campaign milestones

Start each campaign at iteration 0 with its original baseline. For each retained version, record one row per distinct control (predecessor and original baseline) under the same iteration. Mark missing comparisons pending with unknown times. Use the experiment’s position in the campaign, including intervening unsuccessful tests. Keep earlier rows if a change is later reversed. Link the evidence for each version.

| Campaign | Iteration | Experiment / version | Change | Timing scope | Timed control ID | Control median | Version median | Unit | Net production lines vs original | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|

Use matched measurements from the experiment. For iteration 0, repeat the baseline median in both columns. Keep different timing scopes separate. Record the actual timed control even if it was an intermediate version. Only normalize directly matched timings to the original baseline. Never chain ratios.

Count net lines from the original source to the retained version using the [scorecard](#optimization-scorecard) rules. Mark missing or inseparable measurements unknown. Link later timing checks to the same iteration.

## Stopping assessment

Update when reassessing or stopping optimization.

- **Objective and evidence** — Target, current result, variability and relevant test IDs
- **Remaining cost** — Dominant operation and profile evidence. Is the profile still representative?
- **Algorithm review** — What work is essential? What could be avoided or evaluated differently?
- **Expected benefit** — Savings at the requested scope, uncertainty, verification cost, risks and remaining budget
- **Decision** — Continue, pause or finish. Give the reason and the next decisive test or condition for resuming.

## Experiment history

| ID | Date | Kind | Baseline | Target | Measured result and scope | Decision |
|---|---|---|---|---|---|---|

Move completed tests here, newest first. Link each ID to its evidence. Include failures and inconclusive results. Use Recommended or Rejected for performance decisions and Pass or Fail for numerical checks. Either can be Inconclusive. Record adoption separately.

## Baselines

Give each distinct setup an ID. Retain earlier baselines.

- Revision, build, inputs, hardware, ranks, threads and decomposition
- Grid, levels, forcing, physics, timestep, coupling and output cadence
- For performance tests, timing unit, interval and measured bottleneck

## Evidence

Use one heading per ID or link to an existing run note. Record shared settings once. Include only applicable details.

### Evidence for ID

- Hypothesis, relevant prior IDs, reason for retest and setup differences
- Operation, test or change, reproduction command and evidence location
- Expected result, tolerance, measured difference with units and checks still pending
- For performance, warmup, paired timings, median reduction, MAD, wins and timing scope
- Code impact where measurable, production lines added / removed / net, test and documentation changes separately, storage, dependencies, options and simplifications
- Decision, limitations, next action and adoption revision if applicable. State which compiler, layout and workload comparisons support portability and where results differ.
- Optional cost evidence. Sum allocated cores × elapsed hours per job once, identifying included builds, retries and idle time. For positive savings, estimate break-even runs as measured optimization cost divided by median savings per comparable run in the same units. State assumptions and exclusions. Leave unknown when cost or savings are uncertain.

## Optimization scorecard

Use one compact row per measured scope. Link the original baseline and final experiment IDs. Give the verification status and any missing checks. Mark missing values unknown, including unmeasured memory changes.

| Scope | Control → candidate (median, units) | Paired reduction ± MAD (percentage points) | Median time saved | Speedup | Production + / − / net | Extra memory | Numerical checks | Decision |
|---|---|---|---|---|---|---|---|---|

Use median paired reduction, 100 × (control − candidate) / control per pair. Report the median of paired control minus candidate times in the stated unit. Negative savings indicate a slowdown. MAD is the median absolute deviation of the paired percentages. Speedup is median control time divided by median candidate time. Net lines equal additions minus removals in the final diff. Exclude formatting, tests and documentation. Never sum intermediate gains or line counts.
