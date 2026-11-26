from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class ParseContext:
    frontend_version: str | None = None
    source_artifact_sha256: str | None = None


@dataclass(frozen=True)
class ParseResult:
    frontend_key: str
    parser_version: str
    source_artifacts: tuple[dict[str, object], ...]
    facts: tuple[dict[str, object], ...]
    warnings: tuple[str, ...]


class FrontendParser(Protocol):
    frontend_key: str
    parser_version: str

    def can_parse(self, archive_manifest: tuple[str, ...]) -> bool: ...
    def parse(self, safe_root: str, context: ParseContext) -> ParseResult: ...
