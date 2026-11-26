# Canonical data contracts
> Type: Reference · Status: Planned · Verified against: no-git

## 1. Purpose and scope
Defines canonical payload objects passed between frontend parsers, validators, API and benchmark engine. Entity ownership remains in `IDENTITY_MODEL.md`.

## 2. Definitions used in this file
| Term | Definition |
|---|---|
| Canonical fact | Normalized field/value with provenance and verification status. |
| Provenance | Original artifact, path/line, extraction method and timestamp. |
| Contract version | Version of the JSON schema used for a payload. |
| Unknown value | Explicit absence of reliable evidence. |

## 3. Specification
| Object | Required fields | Rules |
|---|---|---|
| ParseEnvelope | `schema_version`, `frontend_key`, `parser_version`, `source_artifacts`, `facts`, `warnings` | Reject unknown major schema versions. |
| Fact | `path`, `value`, `status`, `source`, `confidence` | Every fact has provenance; unknown values are explicit. |
| FactSource | `artifact_sha256`, `member_path`, `locator`, `extractor` | Locator is line range or structured JSON path. |
| DeviceProfile | `manufacturer`, `marketing_name`, `model_code`, `hardware`, `software` | Static catalogue and observed session data remain separate. |
| RunConfiguration | `game_build`, `device_variant`, `frontend_version`, `components`, `game_settings`, `environment` | Configured and effective settings are distinct. |
| MeasurementBatch | `metric_schema_version`, `source`, `sample_unit`, `samples`, `captured_at` | Raw samples retained or content-addressed. |
| MetricResult | `name`, `value`, `unit`, `algorithm_version`, `sample_count`, `validity` | Value computed by deterministic code. |
| PublicProjection | sanitized identifiers, public fields, metric summary, review status | Must not include email, raw paths, private logs or secrets. |

### Fact status enum
`configured`, `effective`, `detected`, `loaded`, `observed`, `user_reported`, `unknown`, `conflicted`, `not_exported`, `not_applicable`.

### Confidence enum
`high`, `medium`, `low`, `unknown`. Confidence describes evidence strength, not truth probability.

## 4. Algorithms
Validate incoming payload against a versioned JSON Schema, validate units and enums, normalize only known aliases, preserve unknown source fields in a private extension object, and write the canonical envelope only after validation.

## 5. Examples
Example fact: `{ "path": "cpu_translation.preset", "value": "PERFORMANCE_TSO", "status": "effective", "source": { "artifact_sha256": "<sha256>", "member_path": "device.txt", "locator": "line:13-14", "extractor": "droiddeck-parser/0.1.0" }, "confidence": "high" }`.

## 6. Forbidden
Never infer `loaded` from a launch argument, infer active DXVK/VKD3D from environment variables alone, convert unknown to a default, or mix raw telemetry with AI-authored prose in numeric fields.

## 7. Extension points
New frontend-specific fields go under namespaced extensions and can be promoted into common paths only after a schema review and compatibility test.

## 8. Suggested stack (non-binding)

[PROPOSED] The accepted project stack is Next.js + TypeScript, FastAPI + Python, PostgreSQL, Python workers, Tailwind CSS, shadcn/ui and Apache ECharts. This is a non-binding implementation choice; contracts and behavior in this file remain authoritative.

## Open items
none

## See also
See `00_DOCS_INDEX.md` for the documentation catalogue and reading order.
