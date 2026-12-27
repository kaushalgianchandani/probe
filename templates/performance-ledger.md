# PROBE performance log

Default location is `<model-root>/PROBE_LOG.md`. Keep this template blank in the skill directory. Give each baseline an ID and retain earlier baselines when the setup changes.

## Baseline

- Baseline ID, revision, build, inputs, hardware, ranks, threads and decomposition
- Grid, vertical levels, forcing, physics, timestep, subcycling and output cadence
- Wall time per simulated day or orbit, measured bottleneck, scope and remaining budget

## Inventory

| Rank | ID | Target | Candidate | Expected impact | Status |
|---|---|---|---|---|---|
| 1 | A | | | | Pending |

Keep IDs fixed when reranking. Use Pending, **Active** (one test) or Deferred. Name the routine or calculation under Target. Give retests and combinations new IDs and link earlier attempts.

**Next test** — Record the candidate ID, command, stopping criterion and any blocker. For a running test, include its job or session ID.

## Experiment history

Move each finished attempt here under its original ID. Keep earlier results, including failures. Use Recommended, Rejected or Inconclusive. Record adoption separately.

| ID | Date | Baseline | Target | Change | Measured saving and scope | Decision and reason |
|---|---|---|---|---|---|---|

Label savings by routine, calculation or whole model. Write “untimed” if a check failed before timing. Link each row to its evidence below or in existing logs.

### Evidence for ID

- Relevant setup differences, prior IDs and reason for any retest
- [ ] Checklist item and evidence from the measured routine
- Applicable catalogue ID, if any, and which technical assumptions hold here
- Change or combination and reproduction command
- Correctness criterion, measured differences and pending checks
- Warmup, paired timings, median paired reduction, MAD, wins and measured scope
- Verdict (recommend, reject or inconclusive), reason and next test
- Adoption status and new baseline revision, if adopted
