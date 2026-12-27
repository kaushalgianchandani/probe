# PROBE performance log

Use one local log per model. Keep previous evidence when the baseline changes.

## Baseline

- Revision, build, inputs, hardware, ranks, threads and decomposition
- Grid, vertical levels, forcing, physics, timestep, subcycling and output cadence
- Wall time per simulated day or orbit, measured bottleneck, scope and remaining budget

## Inventory

| Rank | ID | Candidate | Expected impact | Status | Measured saving |
|---|---|---|---|---|---|
| 1 | A | | | Pending | |

Keep IDs fixed. Use **Active** for the current test only. Other states are Pending, Recommended, Rejected, Inconclusive, Deferred and Adopted. Label measured savings by scope (kernel or whole model). Give combinations a separate ID and list their members.

**Next test** — Record the candidate ID, command, stopping criterion and any blocker. For a running test, include its job or session ID.

## Evidence by candidate

Repeat this section per comparison. Link to raw logs. Tick a check once tested, even if the candidate failed.

### ID · Date · Candidate

- Baseline revision and any differences from the setup above
- [ ] Checklist item and evidence from the measured routine
- Applicable catalogue ID, if any, and which technical assumptions hold here
- Change or combination and reproduction command
- Correctness criterion, measured differences and pending checks
- Warmup, paired timings, median paired reduction, MAD, wins and measured scope
- Verdict (recommend, reject or inconclusive), reason and next test
- Adoption status and new baseline revision, if adopted
