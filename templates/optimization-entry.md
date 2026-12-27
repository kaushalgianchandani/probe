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
---

# Change and affected operation

**Context** — Record the grid size, active physics, staggering, compiler, hardware and parallel layout. Use project routine names for wrappers. Name underlying MPI calls only when confirmed.

**Mechanism** — Explain the measured cost, the change and why it might help.

**Transfer test** — Identify essential dependencies, counterexamples and the smallest comparison another developer can run.

**Evidence** — Cite the control and patch, workload, timing window, repetitions, spread and units. Separate kernel and full-run measurements. Identify confounders and missing data.

**Correctness** — State the checks, tolerances, results and limitations.

**Decision** — Use adopted, rejected, inconclusive or pending. Distinguish the project decision from how widely the result applies. Include a reproducible reference.
