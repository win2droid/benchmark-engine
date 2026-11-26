from __future__ import annotations

import argparse
import json
from importlib.resources import files

from win2droid_benchmark_engine import __version__


def main() -> int:
    parser = argparse.ArgumentParser(prog="win2droid-benchmark", description="Win2Droid deterministic benchmark engine")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("--show-metric-catalog", action="store_true", help="Print the versioned metric catalogue")
    args = parser.parse_args()
    if args.show_metric_catalog:
        catalog = files("win2droid_benchmark_engine.metrics").joinpath("metric-catalog.v1.json")
        print(json.dumps(json.loads(catalog.read_text(encoding="utf-8")), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
