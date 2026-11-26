# Win2Droid Benchmark Engine

A separately versioned Python component for frontend log parsing, canonical configuration extraction, telemetry validation and deterministic benchmark calculations used by Win2Droid Atlas.

## Responsibility

- Parse supported Android PC-compatibility frontend diagnostics (DroidDeck first; Winlator, GameHub, GameNative and WinNative adapters are planned).
- Normalize evidence-backed configuration facts into versioned contracts.
- Validate benchmark telemetry and calculate metrics using deterministic, versioned algorithms.
- Preserve source provenance, parser version, algorithm version, sample count and validity grade.
- Expose a Python package and CLI for Atlas workers and standalone fixture tests.

## Explicit non-responsibilities

This engine does not accept public uploads, extract untrusted archives, execute/load binaries, scan malware, authenticate users, access the Atlas database, call AI models or publish results. Atlas performs upload security and provides only a bounded workspace of policy-approved extracted text/configuration artifacts.

## Current maturity

This is an initial package skeleton. The parser adapters are placeholders; DroidDeck detection currently recognizes a `diagnostics-manifest.json` manifest entry, but parsing is not implemented. Metric identifiers and algorithms are specified, but the calculations are not yet implemented. Do not advertise any frontend as fully supported until fixtures, implementation and golden tests pass.

## Quick start

Requires Python 3.12+.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m win2droid_benchmark_engine --version
python -m win2droid_benchmark_engine --show-metric-catalog
pytest
```

## Contract ownership

`src/win2droid_benchmark_engine/contracts/` is authoritative for parser output schemas. `src/win2droid_benchmark_engine/metrics/` owns metric identifiers, units and requirements. Consumers must pin a released package version and validate against the corresponding schema. Breaking contract changes require a major version and migration notes.

## Safety invariants

- The engine receives a safe extracted workspace, never an original archive.
- No archive member is executed or loaded.
- Parsers use bounded reads/time/recursion and cannot make network requests.
- Missing or conflicting settings stay unknown/conflicted; never guess effective settings from configured values.
- Metrics are calculated from validated telemetry only. AI-authored text is never a metric source.
- Invalid or insufficient measurements produce an invalid/incomplete result, not fabricated numbers.

## Integration

Atlas consumes this repository as a pinned Python distribution/worker. Analysis receives only schema-valid output and evidence references. The engine has no runtime dependency on either repository's source tree.
