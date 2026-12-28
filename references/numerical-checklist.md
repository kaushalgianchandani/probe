# Numerical verification for GCMs

Start from one observable and a specific failure hypothesis. Check the model log for prior evidence. Use the smallest test that can distinguish a numerical defect from an input, diagnostic or physical effect. Stop once the question is answered. List material checks still pending.

## Choose the relevant check

- [ ] **Timing and reuse.** Trace the read and write order across substeps. Does removing a calculation reuse a value after the state, grid or forcing changed?
- [ ] **Coupled convergence.** After the final update, recompute each residual from the same state. Does every equation meet its original tolerance? Test a stalled iteration and confirm that the solver recovers or reports failure before a provisional state can advance the model.
- [ ] **Valid inputs.** Inspect the first invalid operation. Check units, finite values, wet or active masks, minimum layer mass and denominators. Distinguish missing data from a physical zero.
- [ ] **Boundaries and communication.** Compare an interior point with an edge, masked cell or rank boundary. Check halo freshness, vector orientation and flux signs. Expect symmetry or antisymmetry only when the equations, initial state and forcing support it.
- [ ] **Precision.** Repeat a suspect sum or difference with an independent higher-precision or compensated calculation. Separate accumulation error from a missing source or flux.
- [ ] **Budgets.** Compare storage change with integrated sources, sinks and boundary exchanges in matching units and time windows. Account for moving boundaries, coupling and dissipation. Check local and unsigned errors as well as the signed global sum.
- [ ] **Diagnostics.** Match sample times, averaging, weights, staggering and coordinate conventions. Check whether the discrepancy exists in the prognostic state.

## Escalate only as needed

1. **Prediction.** State the expected value, sign, units or convergence rate. Set tolerances before testing using theory, resolution, precision or an established model criterion.
2. **Isolated test.** Exercise the actual operation on known inputs. Pair a null case with a nonzero response where possible. An independent reference can expose a defect shared by two builds.
3. **Conservation and boundaries.** Apply the relevant checks above. Locate the earliest failing stage before attributing a cause.
4. **Short integration.** If feedback matters, use an authorized local case. Vary one factor such as timestep, resolution, rank count or restart point.
5. **Regression.** Compare matched runs with identical inputs and clocks. Report numerical differences separately from runtime. If a fix exists, demonstrate the failure on the original and repeat the same test.
6. **Scientific validation.** Identify what requires longer runs or independent data. Obtain explicit approval before expensive work.

## Report

Give a scoped **Pass**, **Fail** or **Inconclusive** with the expected and measured values, units, tolerance, reproduction command and next step. Distinguish a confirmed failure from a suspected cause. If evidence is missing, say what would resolve it. A passing test covers only the conditions exercised.

Use the model log when authorized. With `verbose`, show each applicable check and its outcome. With `quiet`, summarize the verdict and limitations. Verification alone does not authorize a fix.
