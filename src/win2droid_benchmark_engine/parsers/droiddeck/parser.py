from win2droid_benchmark_engine.parsers.contracts.base import ParseContext, ParseResult


class DroidDeckParser:
    """Initial parser placeholder; safe extraction and parsing are not implemented yet."""

    frontend_key = "droiddeck"
    parser_version = "0.1.0-placeholder"

    def can_parse(self, archive_manifest: tuple[str, ...]) -> bool:
        names = {name.lower().replace("\\", "/") for name in archive_manifest}
        return any(name.endswith("diagnostics-manifest.json") for name in names)

    def parse(self, safe_root: str, context: ParseContext) -> ParseResult:
        raise NotImplementedError("DroidDeck ZIP parsing is planned; no upload is safe to process yet.")
