import json
from pathlib import Path


def test_parse_schema_is_valid_json():
    path = Path(__file__).parents[1] / "src/win2droid_benchmark_engine/contracts/parse-envelope.v1.schema.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["properties"]["schema_version"]["const"] == "1.0"
    assert "source_artifacts" in data["required"]


def test_metric_catalog_is_valid_and_versioned():
    path = Path(__file__).parents[1] / "src/win2droid_benchmark_engine/metrics/metric-catalog.v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["schema_version"] == "1.0"
    assert data["metrics"]
