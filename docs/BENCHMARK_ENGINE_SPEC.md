# Deterministic benchmark engine
> Type: Reference · Status: Planned · Verified against: no-git

## 1. Purpose and scope
Defines input telemetry, metric algorithms, validation and result confidence. Test scenario design is owned by `BENCHMARK_METHODOLOGY.md`.

## 2. Definitions used in this file
| Term | Definition |
|---|---|
| Frame timestamp | Monotonic presentation time for a frame. |
| Frame interval | Difference between adjacent valid frame timestamps. |
| Sample window | Bounded time interval included in a calculation. |
| Algorithm version | Identifier for exact metric formula and filtering behavior. |
| Measurement validity | Whether source data is sufficiently complete and relevant. |

## 3. Specification
| Metric | Input | Unit | Calculation / validity |
|---|---|---|---|
| Average FPS | Valid frame intervals | frames/s | `1000 / mean(frame_interval_ms)`; only if timestamps are verified game frames. |
| 1% low FPS | Valid frame interval distribution | frames/s | Versioned low-tail convention; percentile frame time converted to FPS. Must state exact convention. |
| 0.1% low FPS | Valid frame interval distribution | frames/s | Same explicit convention at 0.1% tail; sample count must be sufficient. |
| Frame-time P50/P95/P99 | Valid frame intervals | ms | Percentile over ordered intervals using versioned percentile method. |
| Stutter count | Frame intervals and threshold | count | Count intervals exceeding scenario-defined threshold; threshold is stored. |
| Battery drain | Battery readings over time | %/hour or mWh | Compute only when sampling interval/source and charge state are known. |
| Thermal delta | Temperature series | °C | End minus start and peak; sensor identity retained. |

### Input schema
Samples include `timestamp_ns` or `frame_interval_ms`, `source`, `surface/layer identity` where available, `sampled_at`, unit, sequence number and capture metadata. Reject non-monotonic timestamps, duplicate sequence data, invalid units, negative intervals and insufficient sample sizes.

### Validity grades
- `verified`: source is tied to the intended game surface and meets methodology checks.
- `qualified`: useful telemetry exists but has a documented limitation.
- `unverified`: source cannot establish game-frame semantics.
- `invalid`: corrupt, contradictory or insufficient data.

## 4. Algorithms
Sort samples by monotonic timestamp; remove only documented duplicate/invalid samples; calculate intervals; validate time window and sample count; calculate metrics using `algorithm_version`; persist sample count, source and validation flags; do not return a metric when minimum requirements fail. Metric formula definitions are versioned and covered by golden tests.

## 5. Examples
Given four verified frame intervals `[16, 17, 16, 18]` ms, average interval is 16.75 ms and average FPS is approximately 59.70. This tiny array is an arithmetic example only and is not enough for a publishable 1% low.

## 6. Forbidden
Never calculate FPS from display refresh rate, a compositor counter or an AI narrative without validated frame sample semantics. Never calculate lows from average FPS. Never drop outliers silently. Never overwrite raw samples after a metric correction.

## 7. Extension points
New metrics require unit, source semantics, minimum sample count, algorithm version, test vectors and dashboard display metadata.

## Open items
none

## See also
See `00_DOCS_INDEX.md` for the documentation catalogue and reading order.
