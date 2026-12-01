
import hashlib
import json
from pathlib import Path

# Only monitor this test folder
TEST_FOLDER = Path("test_folder")
BASELINE_FILE = Path("baseline.json")


def hash_file(path):
    """Calculate a file's SHA-256 hash in chunks."""
    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha256.update(chunk)

    return sha256.hexdigest()


def load_baseline():
    """Load previous hashes, if a baseline exists."""
    if BASELINE_FILE.exists():
        try:
            with open(BASELINE_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError) as error:
            print(f"Warning: Could not load baseline: {error}")

    return {}


def save_baseline(hashes):
    """Save current hashes for future comparison."""
    try:
        with open(BASELINE_FILE, "w", encoding="utf-8") as file:
            json.dump(hashes, file, indent=4)
    except OSError as error:
        print(f"Warning: Could not save baseline: {error}")


def main():
    if not TEST_FOLDER.exists():
        print("Error: test_folder does not exist.")
        return

    if not TEST_FOLDER.is_dir():
        print("Error: test_folder is not a directory.")
        return

    previous_hashes = load_baseline()
    current_hashes = {}

    print("SHA-256 File Integrity Monitor")
    print("-" * 35)

    # Scan files inside test_folder only
    for path in sorted(TEST_FOLDER.iterdir()):
        if not path.is_file():
            continue

        try:
            file_hash = hash_file(path)
            current_hashes[path.name] = file_hash

            print(f"\nFile: {path.name}")
            print(f"SHA-256: {file_hash}")

            if path.name not in previous_hashes:
                print("Status: New file")
            elif previous_hashes[path.name] != file_hash:
                print("Status: CHANGE DETECTED!")
            else:
                print("Status: Unchanged")

        except (OSError, PermissionError) as error:
            print(f"\nCould not read {path.name}: {error}")

    # Preserve old hashes for files that could not be read
    for name, old_hash in previous_hashes.items():
        if name not in current_hashes:
            file_path = TEST_FOLDER / name
            if file_path.exists():
                current_hashes[name] = old_hash

    if not previous_hashes:
        print("\nFirst scan completed. Baseline created.")
    else:
        print("\nScan completed. Files compared with previous baseline.")

    save_baseline(current_hashes)


if __name__ == "__main__":
    main()
