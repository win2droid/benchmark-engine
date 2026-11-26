from win2droid_benchmark_engine.parsers.droiddeck.parser import DroidDeckParser
from win2droid_benchmark_engine.parsers.gamehub.parser import GamehubParser
from win2droid_benchmark_engine.parsers.gamenative.parser import GamenativeParser
from win2droid_benchmark_engine.parsers.winlator.parser import WinlatorParser
from win2droid_benchmark_engine.parsers.winnative.parser import WinnativeParser


def test_droiddeck_manifest_signature_is_recognized():
    parser = DroidDeckParser()
    assert parser.can_parse(("diagnostics-manifest.json",)) is True


def test_other_adapters_do_not_claim_support_yet():
    assert GamehubParser().can_parse(("diagnostics-manifest.json",)) is False
    assert GamenativeParser().can_parse(("diagnostics-manifest.json",)) is False
    assert WinlatorParser().can_parse(("diagnostics-manifest.json",)) is False
    assert WinnativeParser().can_parse(("diagnostics-manifest.json",)) is False
