---
id: ""
model: ""
revision: ""
language: ""
grid: ""
vertical_coordinate: ""
memory_layout: ""
parallelism: ""
decomposition: ""
communication: []
kernel: ""
routines: []
bottleneck: ""
technique: ""
outcome: ""
scope: ""  # routine, component or whole model
control_median: null
candidate_median: null
time_unit: ""
median_saved: null  # paired control minus candidate, same time unit
paired_reduction_pct: null
mad_percentage_points: null
production_lines_added: null
production_lines_removed: null
production_lines_net: null
---

# Change and affected operation

Use the [scorecard](performance-ledger.md#optimization-scorecard) definitions. Leave the ID for maintainers. For a campaign, link the constituent experiments and reserve the metadata above for the final comparison against the original baseline. Optionally include a [milestone table](performance-ledger.md#campaign-milestones) below with cleared values and shareable IDs. Omit private evidence links. Give the timing scope and any measured memory change.

**Context** — Record the grid size, active physics, staggering, compiler, hardware and parallel layout. Use project routine names for wrappers. Name underlying MPI calls only when confirmed.

**Campaign provenance (optional)** — Include only cleared [setup and usage details](performance-ledger.md#campaign-provenance). Omit session identifiers and private prompts. For campaigns, summarize candidate decisions and include benchmark core-hours and break-even assumptions only if known and cleared.

**Mechanism** — Explain the measured cost, the change and why it might help.

**Transfer test** — Identify essential dependencies, counterexamples and the smallest comparison another developer can run.

**Evidence** — Cite the control and patch, workload, timing window, repetitions, spread and units. Separate kernel and full-run measurements. Identify confounders and missing data.

**Correctness** — State the checks, tolerances, results and limitations.

**Decision** — Use adopted, rejected, inconclusive or pending. Distinguish the project decision from how widely the result applies. Include any portability regressions and a reproducible reference.
