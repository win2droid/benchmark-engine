# Benchmark methodology and comparability
> Type: Reference · Status: Planned · Verified against: no-git

## 1. Purpose and scope
Defines how benchmark runs are designed, measured, repeated and compared. Exact calculations are owned by `BENCHMARK_ENGINE_SPEC.md`.

## 2. Definitions used in this file
| Term | Definition |
|---|---|
| Scenario | Repeatable game scene/route and action sequence. |
| Warm-up | Pre-measurement period for shader/cache/thermal stabilization. |
| Frame time | Time between successive presented frames, in milliseconds. |
| 1% low | Low-tail performance statistic calculated from the documented frame-time distribution. |
| 0.1% low | More extreme low-tail performance statistic. |
| Comparable run | Run meeting the same scenario/build and stated comparability constraints. |
| Evidence grade | Label describing source quality and completeness, not a performance score. |

## 3. Specification
### Required test metadata
| Category | Required fields |
|---|---|
| Game | game release/build, patch/mod manifest, executable fingerprint where available |
| Device | exact model/variant, SoC, GPU, RAM, Android build and system driver |
| Frontend | name, version/build, container/runtime configuration, components and effective graphics path |
| Game settings | configured resolution, API/renderer settings, quality options, mods |
| Environment | charger/bypass, battery level, Game Assistant/OEM profile, Android Game Mode, power saver, orientation, background load, ambient temperature if measured |
| Scenario | route/scene, actions, duration, warm-up, capture source, repetitions |
| Results | source samples, units, metric algorithm version, sample count, validity and known gaps |

### Proposed test protocol
[PROPOSED] Use one documented scenario, fixed game build and settings, a warm-up period, at least three measured repetitions for a verified profile, and report median plus spread. A test that cannot repeat the same scene is labelled observational, not directly comparable.

### Metric source quality
- Raw frame-present timestamps or a validated frame-time trace are preferred.
- A frontend overlay log is acceptable only when its sample semantics and capture path are documented.
- Display refresh counters, compositor scene counters and estimated FPS are not automatically game FPS.
- Android FrameTimeline/SurfaceFlinger traces may not represent every app/game surface path; verify the layer and frame source.
- Screenshots prove configuration or visible state, not average FPS.

### Comparison dimensions
Game build, scenario revision, render resolution, renderer/API path, driver/runtime versions and environmental conditions must be visible. If material dimensions differ, comparison is either blocked or labelled non-comparable.

## 4. Algorithms
For each repetition, retain raw samples and metadata; calculate metrics using the same methodology version; test plausibility and timestamp ordering; then summarize central tendency and variability. Mark the result as unverified if source telemetry cannot be tied to the game surface or scenario.

## 5. Examples
Three IGI 2 runs with the same game build, 2560×1600 configured resolution, same DroidDeck/runtime stack and same mission route can form a comparison group if frame timestamps come from the game surface and test conditions are sufficiently close. A different renderer or 1280×720 resolution must be shown as a different condition.

## 6. Forbidden
Do not rank a run with no measured FPS. Do not derive 1% lows from average FPS. Do not compare unlike scenarios silently. Do not merge battery/thermal conditions into one unqualified score. Do not use AI estimates as measurements.

## 7. Extension points
Scenario definitions can be added per game. A future companion app may automate device capture, but all collected fields remain subject to the same evidence requirements.

## Open items
none

## See also
See `00_DOCS_INDEX.md` for the documentation catalogue and reading order.
