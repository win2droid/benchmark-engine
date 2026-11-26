# How to add a frontend log parser
> Type: How-to · Status: Planned · Verified against: no-git

## Goal and when to use this
Add support for a new Android frontend while preserving the canonical data contract and provenance. Use this guide for Winlator, GameHub, GameNative, WinNative and future frontends.

## Prerequisites
- Read `LOG_INGESTION_SPEC.md`, `DATA_CONTRACTS.md`, `FRONTEND_CONFIGURATION_MATRIX.md` and `SECURITY.md`.
- Obtain a legally shareable, sanitized diagnostic fixture for each frontend/version family.
- Do not request or execute a game binary; parser fixtures contain diagnostic logs/configuration only.

## Steps
1. Create `parsers/<frontend_key>/` and a parser module; expected output: adapter package exists with a stable `frontend_key`.
2. Inventory archive members without extracting them; expected output: fixture manifest lists paths, sizes and detected formats.
3. Define versioned frontend-detection signatures; expected output: positive and negative fixtures distinguish this frontend from others.
4. Implement `can_parse` and `parse` against the `FrontendParser` protocol; expected output: parser returns a `ParseResult` with warnings and facts.
5. Map source settings to canonical paths and statuses; expected output: each fact carries artifact hash, member path, line/JSON locator, parser version and confidence.
6. Add golden tests for known settings, unknown fields, truncation, conflicting values and malicious path names; expected output: tests prove fail-closed bounded behavior.
7. Update `FRONTEND_CONFIGURATION_MATRIX.md`; expected output: coverage row is version-scoped and fixture-backed.
8. Run contract, parser and security tests; expected output: no contract or security regression.

## Verify it worked
The adapter is discovered by the parser registry, produces a schema-valid `ParseEnvelope` and has a verified frontend/version coverage row. Unsupported values remain source facts or unknowns rather than being guessed.

## Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| Wrong frontend matched | Signature too broad. | Add negative fixtures and require multiple independent markers. |
| Setting marked active from env var | Status semantics conflated. | Record as configured; require runtime load evidence for loaded/active. |
| Parser hangs on malformed file | Unbounded parse or encoding path. | Apply byte/time/recursion limits and terminate worker on timeout. |
| Fixture fails due private paths | Raw upload was not sanitized. | Replace with synthetic usernames/paths and verify no personal data remains. |
