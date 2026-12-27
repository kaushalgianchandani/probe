# PROBE log

Keep this file at `<model-root>/PROBE_LOG.md`. Leave the installed template blank.

## Current decision

- **Scope and baseline** — Target, baseline ID and remaining budget
- **Decision** — What the evidence supports and what remains uncertain
- **Next test** — ID, command, stopping criterion and any blocker. Include a job or session ID for a running test.

[Inventory](#inventory) · [History](#experiment-history) · [Baselines](#baselines) · [Evidence](#evidence)

## Stopping assessment

Update when reassessing or stopping optimization.

- **Consecutive unsuccessful candidates** — Count and IDs
- **Remaining opportunities** — What the profile and algorithm review suggest
- **Estimated savings** — Scope and evidence, or unknown
- **Recommendation** — Stop or continue, and why
- **Reason to resume** — What new evidence would change the decision

## Inventory

| Rank | ID | Kind | Target | Proposed test | Expected impact | Status |
|---|---|---|---|---|---|---|

Use Performance or Numerical for Kind. Use Pending, **Active**, Paused or Deferred for Status. Keep one active test. Preserve IDs when reranking. Give retests and combinations new IDs and link their predecessors.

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
- Decision, limitations, next action and adoption revision if applicable
