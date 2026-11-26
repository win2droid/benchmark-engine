class GamenativeParser:
    """Parser placeholder. Do not infer support before fixtures and tests exist."""

    frontend_key = "gamenative"
    parser_version = "0.1.0-placeholder"

    def can_parse(self, archive_manifest: tuple[str, ...]) -> bool:
        return False

    def parse(self, safe_root: str, context):
        raise NotImplementedError("Gamenative parser is planned.")
