# Example climate model

All names, files, timings and commits in this demonstration are fictional.

## Inventory

| Rank | ID | Kind | Target | Proposed test | Expected impact | Status | Branch | Source | Reason |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A3 | Performance | Radiation | Reuse optical depths | Fewer column calculations | Open | Atmosphere > Radiation | optical_depth · atmosphere/radiation.f90 | The clear-sky test passed. Cloudy columns still need verification. |
| 2 | O3 | Numerical | Transport | Check tracer flux at tile edges | Confirm mass conservation | Open | Ocean > Tracer transport | advect_tracer · ocean/transport.f90 | The serial budget closed. The parallel test still needs to run. |
| 3 | L1 | Performance | Land | Profile soil heat flux | Unknown | Uninvestigated | Land > Soil | soil_heat · land/surface.f90 | The first profile only measured the total land cost. |

## Experiment history

| ID | Date | Kind | Baseline | Target | Measured result and scope | Decision | Branch | Source | Reason | Commit |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | 2026-01-01 | Performance | B1 | Reuse layer thickness | Radiation time fell from 12 to 11 s. Fluxes agreed bitwise. | Accepted | Atmosphere > Radiation | optical_depth · atmosphere/radiation.f90 | | abc1234 |
| A2 | 2026-01-02 | Performance | B1 | Cache optical depths between steps | Cloudy columns failed the flux check. | Rejected | Atmosphere > Radiation | optical_depth · atmosphere/radiation.f90 | Cloud properties changed before the next call, invalidating the cache. | |
| O1 | 2026-01-02 | Performance | B1 | Reorder tracer loops | Five pairs, three wins. | Unclear | Ocean > Tracer transport | advect_tracer · ocean/transport.f90 | The median gain of 0.3% was smaller than the run-to-run spread of 0.8 percentage points. | |
| O2 | 2026-01-03 | Performance | B1 | Combine halo exchanges | No timing yet. | Deferred | Ocean > Tracer transport | exchange_halos · ocean/communication.f90 | Wait for the tile-edge conservation check before changing communication. | |
