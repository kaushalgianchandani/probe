# Example climate model

This fictional session illustrates how a profile guides the next investigation. All timings, files and revisions are invented.

## Current decision

- Campaign: Fictional climate model
- Stage: Rank
- Activity: Choose the next ocean test
- Profile: The ocean accounts for 60 s of a 100 s coupled model day.
- Rank: Check whether layer thickness changes between calls before testing reuse.

The ocean takes 60 s of a 100 s model day on 16 ranks. Start with repeated geometry calculations in horizontal dynamics. Check that layer boundaries stay fixed before reusing any result. The four-rank run used a different revision and covers one step.

## Runtime profiles

| Profile | Interval | Seconds | Context |
|---|---|---|---|
| Coupled | per model day | 100 | Current · abc1234 · 16 MPI ranks · mean rank times |
| Local | per step | 2 | Historical · bcd2345 · 4 MPI ranks · mean rank times |

| Profile | Branch | Seconds |
|---|---|---|
| Coupled | Ocean | 60 |
| Coupled | Ocean > Horizontal dynamics | 35 |
| Coupled | Ocean > Horizontal dynamics > Geometry reconstruction | 20 |
| Coupled | Ocean > Tracer transport | 14 |
| Coupled | Ocean > Vertical mixing | 6 |
| Coupled | Atmosphere | 32 |
| Coupled | Atmosphere > Radiation | 11 |
| Coupled | Land | 5 |
| Coupled | Sea ice | 3 |
| Local | Ocean | 1.3 |
| Local | Ocean > Horizontal dynamics | 0.84 |
| Local | Ocean > Horizontal dynamics > Geometry reconstruction | 0.44 |
| Local | Atmosphere | 0.55 |

| Profile | Overlap | Seconds |
|---|---|---|
| Coupled | MPI waiting | 8 |

## Inventory

| Rank | ID | Kind | Target | Proposed test | Expected impact | Effort | Status | Branch | Source | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | O4 | Performance | Geometry | Reuse unchanged layer thickness | Unknown | Medium | Proposed | Ocean > Horizontal dynamics > Geometry reconstruction | layer_thickness · ocean/geometry.f90 | First check how often this 20 s calculation repeats with unchanged inputs. Reuse would need regression tests for moving interfaces. |
| 2 | O5 | Performance | Mixing | Check for temporary arrays | Unknown | Low | Proposed | Ocean > Vertical mixing | mix_column · ocean/mixing.f90 | A compiler report can identify copies cheaply. The 6 s mixing total limits possible savings. Neither proposal has a measured saving yet. |
| | A3 | Performance | Radiation | Reuse optical depths | Fewer column calculations | | Open | Atmosphere > Radiation | optical_depth · atmosphere/radiation.f90 | The clear-sky test passed. Cloudy columns still need verification. |
| | O3 | Numerical | Transport | Check tracer flux at tile edges | Confirm mass conservation | | Open | Ocean > Tracer transport | advect_tracer · ocean/transport.f90 | The serial budget closed. The parallel test still needs to run. |
| | L1 | Performance | Land | Profile soil heat flux | Unknown | | Uninvestigated | Land > Soil thermodynamics | soil_heat · land/surface.f90 | The first profile only measured the total land cost. |
| | I1 | Performance | Ice | Profile ice dynamics | Unknown | | Closed | Sea ice · Closed by user | ice_step · ice/dynamics.f90 | The user excluded sea ice from this campaign. |

## Experiment history

| ID | Date | Kind | Baseline | Target | Measured result and scope | Decision | Branch | Source | Reason | Commit |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | 2026-01-01 | Performance | B1 | Reuse layer thickness | Radiation time fell from 12 to 11 s. Fluxes agreed bitwise. | Accepted | Atmosphere > Radiation | optical_depth · atmosphere/radiation.f90 | | abc1234 |
| A2 | 2026-01-02 | Performance | B1 | Cache optical depths between steps | Cloudy columns failed the flux check. | Rejected | Atmosphere > Radiation | optical_depth · atmosphere/radiation.f90 | Cloud properties changed before the next call, invalidating the cache. | |
| O1 | 2026-01-02 | Performance | B1 | Reorder tracer loops | Five pairs, three wins. | Unclear | Ocean > Tracer transport | advect_tracer · ocean/transport.f90 | The median gain of 0.3% was smaller than the run-to-run spread of 0.8 percentage points. | |
| O2 | 2026-01-03 | Performance | B1 | Combine halo exchanges | No timing yet. | Deferred | Ocean > Tracer transport | exchange_halos · ocean/communication.f90 | Wait for the tile-edge conservation check before changing communication. | |
