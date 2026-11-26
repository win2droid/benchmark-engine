class WinnativeParser:
    """Parser placeholder. Do not infer support before fixtures and tests exist."""

    frontend_key = "winnative"
    parser_version = "0.1.0-placeholder"

    def can_parse(self, archive_manifest: tuple[str, ...]) -> bool:
        return False

    def parse(self, safe_root: str, context):
        raise NotImplementedError("Winnative parser is planned.")
