# GCM optimization checklist

Start with a measured cost or a failed numerical check. Choose the questions that fit the evidence. Expand a question’s experiment before editing code. See the [catalogue](catalogue/index.md) for results from similar experiments.

When authorized, record selected questions under Evidence in the model log. Link each to its trial IDs and tick it once the results are recorded. One question can cover several trials. A completed check can rule out a change.

For each new item, give a measurable symptom, one experiment and a failure mode that the verification can detect.

| Approach | When to use it |
|---|---|
| [Computational](#computational) | Repeated work, memory traffic, communication or output limits throughput. |
| [Mathematical](#mathematical) | An expensive function or solver dominates the calculation. |
| [Numerical](#numerical) | A budget fails, small signals disappear or results depend on summation order. |

## Computational

### Timing and portability

- [ ] Could timing noise explain the apparent gain?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Small gains that change sign with run order or processor placement.

  **Try** — Run the same executable under both labels using the same pairing, placement and timing window as the comparison.

  **Verify** — Check that both labels completed the same work. If the unchanged executable shows a similar apparent gain, treat the result as inconclusive. Repeat under steadier conditions before claiming a speedup.

  </details>

- [ ] Does the bottleneck persist with the production compiler?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — A short calculation that spends most of its time in compiler-generated calls, copies or runtime checks.

  **Try** — Inspect the generated code. Where available, repeat the paired test with the production compiler and its usual precision and safety settings.

  **Verify** — Compare each build with its own control. Report gains by toolchain and leave untested configurations open. Preserve numerical safeguards.

  </details>

### Redundant computation

- [ ] Do identical inputs reach the same routine twice?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Count calls per dynamics substep. Two pressure solves can look identical even when the first updates the state.

  **Try** — Compare all inputs and time levels, including module state. Reuse one result only if the call has no required side effects.

  **Verify** — Check pressure and layer masses after each stage. A mass update invalidates the previous pressure.

  </details>

- [ ] Can a later routine reuse an intermediate result?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Trace a field from its producer to the next routine that reconstructs it.

  **Try** — Pass the existing field through one call and measure the avoided work.

  **Verify** — Compare both fields at the point of use. Check halos and any remap between calls.

  </details>

- [ ] Can a calculation move outside a loop?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Inspect metric and coefficient calculations repeated for each tracer or substep.

  **Try** — Move one invariant expression just outside the innermost loop where its inputs stay fixed.

  **Verify** — Test changing pressure, layer heights and masks. A moving grid can invalidate geometry cached across timesteps.

  </details>

- [ ] Are array values overwritten before anything reads them?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Whole arrays cleared or copied at every level, tracer or substep, then filled again.

  **Try** — Trace the first read of each region, including halos. Remove an unused write or initialize once before the loop if every later read still sees the intended value.

  **Verify** — Check traversal order, boundaries, masked regions and restarts. A cell that becomes inactive can retain a stale value. Include any required resets in the timing.

  </details>

- [ ] Does every integration stage need every output?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — A costly derived field rebuilt after the last stage and again after a correction or remap.

  **Try** — Skip only the unused calculation on that stage. Keep outputs needed by the correction itself.

  **Verify** — Check the next stage, diagnostics, restart writes and early exits. Keep all ranks participating in required collectives.

  </details>

- [ ] Do successive lookups follow an ordered coordinate?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — A fresh search of the same table for each sample along a column or trajectory.

  **Try** — Start from the previous interval and advance with the samples. Reset when the table or sequence changes. Keep a general search for unordered access.

  **Verify** — Compare interval indices and interpolated values at exact boundaries, repeated samples, large jumps and reversals. Include the cost of resets and fallback searches.

  </details>

- [ ] Can the model skip inactive cells?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Count expensive solves over land, dry cells or levels below the bottom.

  **Try** — Restrict one loop to existing active ranges. Include the cost of branches or indexing.

  **Verify** — Check shallow columns, coastlines and newly active cells. Preserve any required initialization of masked values.

  </details>

### Memory access and vectorization

- [ ] Does the inner loop access contiguous memory?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Compare array layout with the most frequently executed loop order.

  **Try** — Sweep the contiguous dimension across independent columns. Preserve vertical dependencies.

  **Verify** — Test full and partial columns. Check reductions for changed summation order.

  </details>

- [ ] Is a general reduction expensive for a few fixed inputs?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — A minimum or maximum over the same small number of values at every grid point.

  **Try** — Compare the reduction with an elementwise expression such as `max(a, b, c)` when the number of inputs is fixed by the calculation. Inspect the generated code for temporary arrays and time both forms.

  **Verify** — Check ties, signed zero, invalid inputs and values on either side of any threshold that uses the result. Preserve mask and missing-value rules.

  </details>

- [ ] Are array temporaries necessary?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Inspect compiler reports for copies of slices or whole arrays.

  **Try** — Try a contiguous argument or one local scalar at the measured copy site.

  **Verify** — Confirm the copy disappeared and compare outputs. Overlapping array assignments may require a temporary.

  </details>

- [ ] Can adjacent loops share a pass?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Look for back-to-back sweeps that read the same arrays.

  **Try** — Fuse one pair of independent loops and measure memory traffic or elapsed time.

  **Verify** — Check neighbor reads and vectorization. Fusion can expose partially updated fields or increase register pressure.

  </details>

- [ ] Can validation share the pass that uses the data?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — A scan for invalid values immediately followed by another pass over the same array.

  **Try** — Check each value just before its first use. Keep the separate scan if the entire input must pass before any state changes.

  **Verify** — Put invalid values at the start, middle and end. Check that the same errors or fallbacks occur, no partial updates escape and all ranks still reach required collectives. Time the valid case.

  </details>

- [ ] Would moving the inner loop next to the routine it calls reduce runtime?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — A hot loop that calls a small routine in another module once per level or cell.

  **Try** — Move the loop into the module that owns the operation. Pass one column or block per call while preserving traversal order.

  **Verify** — Compare against the original loop on full and partially masked blocks. Include the cost of any array copies. Check compiler reports before attributing a gain to inlining.

  </details>

- [ ] Is the compiler vectorizing independent work?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Read the optimization report for the hot loop and identify the stated blocker.

  **Try** — Try a simpler loop bound or expose an existing independent calculation to the compiler.

  **Verify** — Check the new report and elapsed time. Never assert independence across a real recurrence.

  </details>

- [ ] Is recomputing cheaper than storing a result?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Identify a large cached array read only once or twice per update.

  **Try** — Compare caching and recomputation on production-sized arrays with identical inputs.

  **Verify** — Measure peak memory and runtime. A small case that fits in cache can reverse the result.

  </details>

### Parallel work and communication

- [ ] Does each stencil need every exchanged halo?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Map neighbor reads to the halo width and direction requested.

  **Try** — Narrow one exchange to the sides and rows actually read.

  **Verify** — Test corners, periodic boundaries, masked faces and ranks owning only one row.

  </details>

- [ ] Which halo cells need local calculations after an exchange?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — A derived field computed on both halo rows when the next stencil reads only one side.

  **Try** — Trace the first read in each direction for each active scheme. Limit the calculation to the rows used and leave communication unchanged.

  **Verify** — Compare boundary tendencies with the control on narrow subdomains, including masked cells. Check later stages for stale halo reads.

  </details>

- [ ] Are unchanged fields exchanged repeatedly?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Trace the last write, previous exchange and next read on both sides of a boundary.

  **Try** — Skip one exchange only if every receiver already holds valid data.

  **Verify** — Compare halo values before the first read, including after restart and on a different decomposition.

  </details>

- [ ] Would sharing boundary results beat local recomputation?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Count duplicated boundary solves, messages and bytes per step.

  **Try** — Compare computing on the owner and exchanging results against repeating the computation locally.

  **Verify** — Time the slowest rank. Verify matching data and repeat across nodes before extrapolating shared-memory gains.

  </details>

- [ ] Does every global reduction need to occur separately?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Identify the first consumer of each collective result and measure waiting time.

  **Try** — Test combining independent reductions with matching operations and synchronization points.

  **Verify** — Preserve convergence and safety checks. Check collective ordering and floating-point sensitivity across rank counts.

  </details>

- [ ] Is work balanced across ranks and components?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Compare minimum, mean and maximum compute time and arrival times at exchanges. Find which coupled component arrives late.

  **Try** — Try placement or an evenly divisible rank count before changing the decomposition.

  **Verify** — Compare wall time and core-hours. Faster averages can hide a slower final rank or a waiting coupler.

  </details>

- [ ] Can communication overlap useful work?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Count interior cells that need no incoming data. Narrow strips can have none.

  **Try** — If enough independent work exists, start one exchange, compute those cells and finish the exchange before boundary reads.

  **Verify** — Check buffer lifetimes and MPI progress. Measure elapsed time including the final wait.

  </details>

### Output and initialization

- [ ] Do startup or output dominate elapsed time?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Time initialization, transfers, diagnostic accumulation and writes separately.

  **Try** — Compare a different buffering or file layout at fixed cadence and precision.

  **Verify** — Verify contents, peak memory, checkpoint compatibility and restart continuity. Report startup and steady integration separately.

  </details>

## Mathematical

- [ ] Can several linear solves share a factorization?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Repeated solves with the same coefficient matrix and different right-hand sides.

  **Try** — Use the existing solver's multiple-right-hand-side interface where available. Confirm that coefficients, active ranges and boundary rows match before grouping solves.

  **Verify** — Check each residual against the original system. Exercise changing coefficients, unequal column depths and solver failure handling. Time packing and copying as well as the solve.

  </details>

- [ ] Can a better initial estimate reduce iterations?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Measure iterations per column and identify slow columns.

  **Try** — Seed the same solver with a quantity already available at this stage. Keep tolerances and iteration limits fixed.

  **Verify** — Compare residuals and the converged solution for cold starts and restarts. Check that both reach the same physical solution.

  </details>

- [ ] Does the solver continue after convergence?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Log the original stopping conditions and iteration counts on representative columns.

  **Try** — Check for a redundant iteration after every required condition has been met.

  **Verify** — Preserve minimum iterations and final updates. Check difficult columns, global convergence and failure handling.

  </details>

- [ ] Can nested solvers converge together?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Count how often an inner solve reaches full accuracy only for the outer update to change its inputs.

  **Try** — Test a provisional inner update per outer pass. Keep the original solve available if progress stalls. Measure total work, including extra outer passes and communication.

  **Verify** — Run the full inner solve before accepting the result, then [recheck both residuals](numerical-checklist.md). Compare with the original solution and exercise the fallback.

  </details>

- [ ] Can some work wait until the solver converges?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Trace the first read of each derived field, including reads by other ranks, diagnostics and stopping tests.

  **Try** — Move work used only by the final solution out of the loop. Complete it before the first consumer on every successful exit.

  **Verify** — Compare final fields, boundary values and conservation budgets. Check early exits and restarts.

  </details>

- [ ] Can an analytical solution replace an iterative inversion?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Identify equations solved repeatedly over a known physical range. Check whether the constraints select a unique root.

  **Try** — Derive an equivalent direct expression and choose a form that avoids cancellation. Retain the original solve where the expression is ill-conditioned.

  **Verify** — Substitute the result into the original equation. Check the physical branch, limiting cases and accuracy against an independent reference near singular points.

  </details>

- [ ] Can equivalent arithmetic reduce expensive operations?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Use a profile and generated code to confirm repeated divisions, powers or function evaluations.

  **Try** — Test one algebraically equivalent expression at the same precision.

  **Verify** — Check cancellation, extreme inputs and conservation. Define tolerances before changing arithmetic order.

  </details>

- [ ] Can a cumulative quantity simplify repeated integration over intervals?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Adjacent cells or bins that repeatedly integrate the same geometric factor over shared boundaries.

  **Try** — Evaluate a cumulative quantity such as enclosed volume once at each boundary. Subtract neighboring values to obtain interval volumes. Include the cost of rebuilding them when boundaries move.

  **Verify** — Compare individual interval contributions and the total with a direct calculation. Test thin intervals, partial overlaps and coincident boundaries. Subtracting nearly equal values can distort local fractions even when the total is conserved.

  </details>

- [ ] Can repeated coordinate transformations be avoided?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Count conversions between grid and geographic components within one update.

  **Try** — Reuse a transformation only at the same location, orientation and time level.

  **Verify** — Check vector direction and flux continuity at staggered faces, poles and tile boundaries where applicable.

  </details>

- [ ] Does a physical bound allow a cheaper evaluation of an expensive function?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Profile roots, powers and transcendental functions. Express the input as a dimensionless ratio. For example, a layer can be thin relative to the local radius even when its thickness varies widely.

  **Try** — First look for an exact simplification. If the project permits approximations, derive a bound on the truncation error over a stated interval. Use that bound to choose a cutoff for a polynomial or series. Keep the original evaluation outside the interval.

  **Verify** — Compare with a higher-precision reference at zero, at extremes and on both sides of the cutoff. Check round-off and any jump at the cutoff. For an inverse, substitute the result into the forward equation. Check conservation and time the full operation including the fallback.

  </details>

## Numerical

For a suspected correctness issue, use the relevant [numerical check](numerical-checklist.md) before timing a change.

- [ ] Does an inactive update change a conserved quantity?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — A conversion to intensive units and back even when all sources for that quantity vanish.

  **Try** — Check an exact zero-source case. If the update should be an identity, test skipping only the redundant conversion. Preserve required diagnostics and global sums.

  **Verify** — Compare local and global inventories. Test small nonzero sources, mixed boundaries and compensating fluxes. A zero global change can hide local transport.

  </details>

- [ ] Does round-off accumulate in a repeated sum?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Check column integrals, cumulative fluxes and parallel reductions. A small global residual can hide larger errors in individual cells.

  **Try** — Replay the same recorded terms in the original order. Compare ordinary, pairwise and compensated (Kahan) sums with a higher-precision reference. If all agree within tolerance, trace the terms entering the sum.

  **Verify** — Measure the worst local error and integrated budget over repeated updates. Check the production compiler flags, since reassociation can erase the compensation. For parallel reductions, vary the rank count and check how partial sums combine. Report the runtime cost separately from the accuracy gain.

  </details>

- [ ] Does subtracting nearly equal quantities erase a physically meaningful difference?

  <details>
  <summary>Experiment and checks</summary>

  **Look for** — Compare the size of the result with the terms being subtracted. Check thin layers, small perturbations and near-equilibrium forces.

  **Try** — Replay representative inputs against a higher-precision reference. Test a factored expression or a stable library function such as `log1p(x)` for `log(1 + x)`.

  **Verify** — Check the exact zero limit and small departures on both sides where physically allowed. Use absolute error near zero. Verify that a real perturbation still produces the expected sign and magnitude.

  </details>
