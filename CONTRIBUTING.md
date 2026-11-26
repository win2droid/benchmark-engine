# Contributing

1. Read `docs/DATA_CONTRACTS.md`, `docs/BENCHMARK_ENGINE_SPEC.md` and `docs/BENCHMARK_METHODOLOGY.md` before changing parser or metric behavior.
2. Use synthetic or sanitized diagnostic fixtures only. Never commit original uploads, game binaries, private paths or personal data.
3. Every parser change needs positive, negative, malformed and conflicting-value tests, with provenance assertions.
4. Every metric change needs a documented formula/version, unit, validity rule, minimum sample requirement and golden test vectors.
5. Keep the package deterministic and offline. Do not add database, web-server, scanner or AI-provider dependencies.
6. Run `pytest` and `ruff check .`; explain any unimplemented behavior or limitation in the pull request.
7. Use Conventional Commits and short-lived branches. Do not force-push or rewrite shared history.
