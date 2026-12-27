# Where to look for GCM speedups

Start with the largest measured cost on the path that determines elapsed time. Match the evidence to the rows below. Skip irrelevant rows. Each suggestion is a hypothesis.

## Computation

Trace the actual timestep. Count calls per simulated day, including dynamics substeps, tracer transport, parameterizations and coupling. Verify that repeated calls see the same state before reusing a result. A second pressure solve after updating layer masses can be essential.

| Observed cost | First experiment | What could invalidate it? |
|---|---|---|
| The same inputs reach an expensive routine repeatedly | Count identical calls. Compute once per distinct input and reuse within the same update. | Moving interfaces, masks, different time levels or hidden state can change the result. |
| Iterative solves dominate | Measure iteration counts. Try a better initial estimate from data already available at that stage. | Keep the convergence test, final equation and safety limits. Check restart dependence. |

## Memory access and vectorization

| Observed cost | First experiment | What could invalidate it? |
|---|---|---|
| Repeated thermodynamic or geometry calculations | Cache only the invariant part of the calculation. Compare against recomputing. | Pressure, composition or height may change between samples. Extra memory traffic can cost more than arithmetic. |
| Poor vectorization or strided memory access | Inspect compiler reports. Sweep the contiguous dimension across independent columns while preserving vertical dependencies. | Changed reduction order, array temporaries, partial columns or compiler-specific gains. |
| Large temporary arrays or repeated passes | Inspect generated code for copies. Try one local scalar or fuse adjacent independent loops. | The compiler may already do it. More live values can slow the loop. |

## Parallel work and communication

| Observed cost | First experiment | What could invalidate it? |
|---|---|---|
| Halo exchanges dominate | Trace the last write and next read on each side. Test one redundant exchange independently. | Verify corners, wet and dry boundaries, one-row ranks and both restart paths. Waiting may reflect load imbalance. |
| Several ranks repeat boundary arithmetic | Compare local recomputation with computing on the owner and exchanging results. | A faster shared-memory test may lose on a network. Count bytes and messages. |
| Uneven work or collective waits | Compare per-rank work and arrival times. Try placement or an evenly divisible rank count before repartitioning. | A change that helps average rank time can slow the last rank. |

For coupled runs, check whether the ocean or atmosphere arrives late at the exchange. Speeding up the waiting component may leave the total time unchanged.

Consider overlap only if useful independent work exists before the receive completes. Consider a different decomposition only after measuring the limits of the current layout.

## I/O and startup

| Observed cost | First experiment | What could invalidate it? |
|---|---|---|
| Output or initialization dominates | Time startup, transfers, diagnostics and writes separately. Test buffering or layout with identical output. | Check file contents, cadence, memory and restart compatibility. |
