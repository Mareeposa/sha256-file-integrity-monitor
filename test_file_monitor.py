import hashlib
from file_monitor import scan_folder
from file_monitor import save_baseline, load_baseline

def test_scan_folder_hashes_files(tmp_path):
    test_file = tmp_path / "sample.txt"
    test_file.write_text("Hello Cybersecurity", encoding="utf-8")

    result = scan_folder(tmp_path, "sha256")

    expected_hash = hashlib.sha256(
        b"Hello Cybersecurity"
    ).hexdigest()

    assert "sample.txt" in result
    assert result["sample.txt"] == expected_hash

def test_scan_folder_includes_subfolders(tmp_path):
    subfolder = tmp_path / "Documents"
    subfolder.mkdir()

    test_file = subfolder / "report.txt"
    test_file.write_text("My report", encoding="utf-8")

    result = scan_folder(tmp_path, "sha256")

    relative_path = str(test_file.relative_to(tmp_path))

    assert relative_path in result

from file_monitor import compare_files


def test_compare_files_detects_added_files():
    baseline = {
        "sample1.txt": "abc123"
    }

    current = {
        "sample1.txt": "abc123",
        "sample2.txt": "def456"
    }

    added, modified, deleted = compare_files(baseline, current)

    assert added == ["sample2.txt"]
    assert modified == []
    assert deleted == []    

def test_compare_files_detects_modified_files():
    baseline = {
        "sample1.txt": "old_hash"
    }

    current = {
        "sample1.txt": "new_hash"
    }

    added, modified, deleted = compare_files(baseline, current)

    assert added == []
    assert modified == ["sample1.txt"]
    assert deleted == []    

def test_compare_files_detects_deleted_files():
    baseline = {
        "sample1.txt": "abc123",
        "sample2.txt": "def456"
    }

    current = {
        "sample1.txt": "abc123"
    }

    added, modified, deleted = compare_files(baseline, current)

    assert added == []
    assert modified == []
    assert deleted == ["sample2.txt"]

def test_save_and_load_baseline(tmp_path, monkeypatch):
    baseline_file = tmp_path / "baseline.json"
    monkeypatch.setattr("file_monitor.BASELINE_FILE", baseline_file)

    test_data = {"sample.txt": "abc123"}

    save_baseline(test_data)
    result = load_baseline()

    assert result == test_data    