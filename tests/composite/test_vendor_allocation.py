from src.composite import vendor_allocation # pyright: ignore[reportMissingImports]
import pytest
import csv
@pytest.fixture(autouse=True)
def clean(tmp_path, monkeypatch):
    vendor_allocation.stages.clear()
    monkeypatch.chdir(tmp_path)
    
def test_pullstages():
    with open("stage_file.csv") as f:
        rows = list(csv.DictReader(f))
        assert rows == [{"Stage Name": "Main", "Stage Capacity": "500", "Stage Location": "North"}]