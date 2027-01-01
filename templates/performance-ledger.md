# Model name

Replace the title with the model name. Keep this file at `<model-root>/PROBE_LOG.md`. Leave the installed template blank.

## Current decision

The live view reads the following one-line fields. Replace placeholders as you work. Use the model repository name for the title and the investigation for Campaign. Use one stage name or Paused or Complete. Keep only notes for stages used in this campaign. Preserve earlier evidence under History.

- Campaign: Investigation name
- Stage: Profile
- Activity: Current operation or latest outcome
- Profile: Baseline, measurement interval and dominant cost
- Rank: Which test comes first and why
- Optimize: What changed and what stayed fixed
- Benchmark: Matched measurements, variability and correctness checks
- Evaluate: Decision, limitations and next step

- **Scope and baseline** — Target, baseline ID and remaining budget
- **Decision** — What the evidence supports and what remains uncertain
- **Next test** — ID, command, stopping criterion and any blocker. Include a job or session ID for a running test.

[Profiling tree](#profiling-tree) · [Inventory](#inventory) · [Runtime profiles](#runtime-profiles) · [Campaigns](#campaigns) · [History](#experiment-history) · [Baselines](#baselines) · [Evidence](#evidence)

## Profiling tree

Start with the model name and label the scope. Give the profiling revision, interval and units once. Mark overlapping costs and stale measurements. Keep recorded branches and include known uninvestigated routines unless the user requests a narrower view. Give a reason for closing work and a condition for resuming deferred work.

Show **N Proposed** and **N Open** beside each branch and ancestor. Count distinct inventory IDs with each status in that subtree, including hidden entries. Count a shared ID once per ancestor. Keep active, deferred and uninvestigated work separate. Omit zero counts.

Show up to three relevant trials per branch. Use +N for remaining entries and point to the corresponding history. Include short commit hashes for adopted changes when available. Replace this example with the actual tree.

```text
Example climate model · 2 Proposed · 2 Open
├── Ocean · 2 Proposed · 1 Open
│   ├── Horizontal dynamics · 1 Proposed
│   │   └── Geometry reconstruction · 1 Proposed
│   │       └── #1 O4  Proposed  Reuse unchanged layer thickness
│   ├── Vertical mixing · 1 Proposed
│   │   └── #2 O5  Proposed  Check for temporary arrays
│   └── Tracer transport · 1 Open
├── Atmosphere · 1 Open
│   └── Radiation · 1 Open
├── Land
│   └── Soil thermodynamics · Uninvestigated
└── Sea ice · Closed by user
```

## Inventory

| Rank | ID | Kind | Target | Proposed test | Expected impact | Effort | Status | Branch | Source | Reason |
|---|---|---|---|---|---|---|---|---|---|---|

Use Performance or Numerical for Kind. For proposals, enter estimated wall time saved per target interval or Unknown. Use Low, Medium, High or Unknown for Effort. Explain the costliest requirement and the [ranking](../SKILL.md#2-rank) in Reason. Use Proposed for an eligible, untested idea. Give each proposal a distinct positive integer rank in the current inventory. Record the target profile under Current decision. Name the next check in Proposed test. Use Open for decisions awaiting review. Use Uninvestigated for a known routine with no specific proposal. Use Staged for prepared runs, Queued after submission and Active while running. Closed ends an investigation. Recorded preserves evidence without a decision. Use one current label per entry. Replace progress with a decision when one is made. Time one test at a time. Record a result or deferral reason for each ID. Preserve IDs when reranking. Give retests and combinations new IDs and link their predecessors.

## Runtime profiles

Optional. Each profile here appears in the interactive tree. Show up to three by default. List the most relevant production profile first so it opens by default. Follow the user’s preferred selection and order, even if they choose more. Keep the totals, branch timings and context of profiles removed from this view under [Evidence](#evidence).

Enter totals before branch timings. Give each configuration a distinct name. State the revision, hardware, rank count, averaging method and whether the measurement is historical in Context. Use an Interval such as `per step` or `per model day`.

| Profile | Interval | Seconds | Context |
|---|---|---|---|

| Profile | Branch | Seconds |
|---|---|---|

Use one measured elapsed time per branch over the same interval as its total. Use the exact inventory path without status labels. Omit unmeasured branches. Never sum nested timers or rank times. A shared timer belongs on the common parent. Percentages divide by the profile total. Changing profiles in the HTML keeps the saved priority order.

**Execution** shows just the selected profile. Use caller paths and include measured parents. Compare each parent with its immediate children using the same clock, rank statistic and window. If nonoverlapping children cover only part of a parent, record the difference as a child named Other work and explain the calculation in Evidence. Leave unknown gaps visible when subtraction is unsafe. Never rescale timings to reach 100%.

List cross-cutting measurements separately. For example, communication time may already contribute to several routines. Each row below appears under Overlapping work in Execution and stays out of the branch totals.

| Profile | Overlap | Seconds |
|---|---|---|

## Interactive tree

The renderer reads Inventory, Experiment history and optional Runtime profiles. Use the same trial ID in Inventory and Experiment history. Connect timings to trials by branch path. Use one row per ID in each table. Inventory gives the current status and history provides the evidence. Record known uninvestigated routines in the inventory too. Keep branch counts consistent with the text tree.

- **Branch** — Separate levels with ` > `, for example `Ocean > Tracer transport`. Omit the model name. Verify callers against the source. Keep a callee under its caller when known, even if the test was first discussed elsewhere. For shared work, select one path and describe the other callers in the evidence. Append ` · Closed by user` to the excluded branch name. Keep its history and defer its proposed tests.
- **Source** — Give the verified routine or module and relative file, for example `advect_tracer · ocean/transport.f90`. Leave unknowns blank.
- **Reason** — Give one sentence for every outcome except Accepted. Mention the actual blocker, result or missing evidence. For Accepted, record the short hash in **Commit** when available.

Keep the table headings and pipe delimiters. Escape a literal pipe as `\|`. Older logs can supply an optional Branch index with one level-three heading per path and ID, Decision, Operation, Source, Reason and Evidence columns. Keep its paths and decisions in sync with the inventory. Link evidence with a local Markdown heading anchor. See the [fictional example](../examples/PROBE-demo.md).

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

| ID | Date | Kind | Baseline | Target | Measured result and scope | Decision | Branch | Source | Reason | Commit |
|---|---|---|---|---|---|---|---|---|---|---|

Move completed tests here, newest first. Link each ID to its evidence. Include failures and inconclusive results. Use Open for a pending decision, Accepted for adoption, Rejected for a failed selection criterion, Unclear for inconclusive evidence and Deferred for work set aside. Put recommendations and numerical pass/fail results in the evidence. Keep test types in Kind. Preserve the original result when the current decision changes.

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

## Log checks

- **Currency** — Do the decision and next step reflect the latest evidence and current baseline?
- **Tree** — Can each active test be traced to an eligible branch and inventory ID? Do proposal and open counts match distinct IDs at every level? Do timings match the source interval, revision and caller path?
- **Coverage** — For the current hotspot, which earlier changes transfer and why? Do checked questions link to trial outcomes?
- **Inventory** — Does the next test still outrank alternatives across eligible branches after the latest batch? Do statuses match the history? Move finished tests out of the queue and retain their outcomes.
- **Evidence** — Does each gain identify its control and scope? Separate measured results from projections and combined gains from individual effects.
- **Continuity** — Are rejection reasons, user exclusions and conditions for resuming deferred work still visible and respected, including in combinations?
