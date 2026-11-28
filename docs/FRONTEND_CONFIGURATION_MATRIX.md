# Frontend configuration and log coverage matrix
> Type: Reference · Status: Planned · Verified against: no-git

## 1. Purpose and scope
Defines how supported setting categories are mapped and how evidence coverage is recorded per frontend/version. It does not guarantee that every setting is present in every log.

## 2. Definitions used in this file
| Term | Definition |
|---|---|
| Captured | A value appears in a known log/export field. |
| Detected | A runtime process/library/driver is observed. |
| Inferred | A conclusion derived from multiple evidence items with a documented rule. |
| User-reported | Contributor supplies a value not proven by logs. |
| Coverage fixture | Sanitized test archive proving parser extraction behavior. |

## 3. Specification
| Frontend | Initial order | Parser state | Coverage requirement |
|---|---:|---|---|
| DroidDeck | 1 | [PLANNED] first complete adapter | Manifest, device report, app/session/events and component/runtime logs. |
| Winlator | 2 | [PLANNED] | Container settings, runtime/graphics logs and version-scoped export. |
| GameHub | 3 | [PLANNED] | Export/log fields must be discovered from verified fixtures. |
| GameNative | 4 | [PLANNED] | Export/log fields must be discovered from verified fixtures. |
| WinNative | 5 | [PLANNED] | Export/log fields must be discovered from verified fixtures. |

### Common coverage categories
| Category | Example canonical paths | Evidence distinction |
|---|---|---|
| Session/display | `display.resolution`, `display.refresh_hz` | configured/effective/observed |
| CPU translation | `cpu_translation.engine`, `cpu_translation.preset` | selected vs runtime active |
| Windows runtime | `windows_runtime.kind`, `windows_runtime.version` | configured vs process-reported |
| Graphics translation | `graphics.dxvk`, `graphics.vkd3d`, `graphics.wined3d`, `graphics.renderer` | env vars do not prove loaded library |
| GPU driver | `graphics.driver.name`, `graphics.driver.version` | selected vs loaded |
| Sync | `sync.ntsync`, `sync.fsync`, `sync.esync` | selected/effective |
| Upscaling/frame generation | `display.upscaler`, `display.frame_generation` | selected/effective/active |
| Game settings | `game_settings.*` | log or user confirmation/screenshot |
| Device environment | `environment.charger`, `environment.oem_game_mode`, `environment.battery_pct` | log/device telemetry/user-reported |
| Performance | `metrics.*` | validated source samples only |

### Coverage status
`configured`, `effective`, `detected`, `loaded`, `observed`, `user_reported`, `unknown`, `conflicted`, `not_exported`, `not_applicable`. These are the exact values in `src/win2droid_benchmark_engine/contracts/parse-envelope.v1.schema.json`; that schema is the owner, so this list must not add or omit a value. Each mapping includes frontend version range, source file, locator, parser test and last verified date.

## 4. Algorithms
The parser coverage table is updated only when a fixture demonstrates the field. Runtime evidence may upgrade a configured value to effective/loaded, but must not overwrite the source observation. A field missing from a log remains `unknown` or `not_exported` depending on verified coverage.

## 5. Examples
Initial IGI 2 source review (not yet a committed parser fixture): the supplied DroidDeck 0.7.11 component/device report records a FEX preset; the logs record frame generation as off; a game graphics option present only in the handwritten notes is user-reported. DXVK/VKD3D environment variables alone are not evidence that those wrappers loaded. Convert these observations into regression fixtures only after sanitization and parser verification.

## 6. Forbidden
Do not claim a whole frontend exports every setting; do not transfer coverage findings from one version to all versions; do not label a component active from an environment variable alone.

## 7. Extension points
Each parser release updates version coverage and tests; the canonical field catalogue remains shared.

## Open items
none

## See also
See `00_DOCS_INDEX.md` for the documentation catalogue and reading order.
