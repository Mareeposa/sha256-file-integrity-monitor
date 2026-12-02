
import hashlib
import json
from pathlib import Path

# Only monitor this test folder
TEST_FOLDER = Path("test_folder")
BASELINE_FILE = Path("baseline.json")

ALGORITHMS = {
    "1": "sha256",
    "2": "sha1"
}


def hash_file(path, algorithm):
    """Calculate a file's hash in chunks."""
    hasher = hashlib.new(algorithm)

    with open(path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            hasher.update(chunk)

    return hasher.hexdigest()


def choose_algorithm():
    """Allow the user to select a hashing algorithm."""
    print("\nChoose a hashing algorithm:")
    print("1. SHA-256")
    print("2. SHA-1")

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice not in ALGORITHMS:
        print("Invalid choice. Please select 1 or 2.")
        return None

    return ALGORITHMS[choice]


def load_baseline():
    """Load saved hashes for both algorithms."""
    if BASELINE_FILE.exists():
        try:
            with open(BASELINE_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            # Preserve hashes from the previous SHA-256 version
            if data and all(isinstance(v, str) for v in data.values()):
                return {"sha256": data}

            return data

        except (json.JSONDecodeError, OSError) as error:
            print(f"Warning: Could not load baseline: {error}")

    return {}


def save_baseline(data):
    """Save hashes for future comparisons."""
    try:
        with open(BASELINE_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError as error:
        print(f"Warning: Could not save baseline: {error}")


def main():
    if not TEST_FOLDER.exists():
        print("Error: test_folder does not exist.")
        return

    if not TEST_FOLDER.is_dir():
        print("Error: test_folder is not a directory.")
        return

    algorithm = choose_algorithm()

    if algorithm is None:
        return

    baselines = load_baseline()
    previous_hashes = baselines.get(algorithm, {})
    current_hashes = {}

    print(f"\n{algorithm.upper()} File Integrity Monitor")
    print("-" * 40)

    # Scan files inside test_folder only
    for path in sorted(TEST_FOLDER.iterdir()):
        if not path.is_file():
            continue

        try:
            file_hash = hash_file(path, algorithm)
            current_hashes[path.name] = file_hash

            print(f"\nFile: {path.name}")
            print(f"{algorithm.upper()}: {file_hash}")

            if path.name not in previous_hashes:
                print("Status: New file")
            elif previous_hashes[path.name] != file_hash:
                print("Status: CHANGE DETECTED!")
            else:
                print("Status: Unchanged")

        except OSError as error:
            print(f"\nCould not read {path.name}: {error}")

    # Preserve previous hashes for files that could not be read
    for name, old_hash in previous_hashes.items():
        if name not in current_hashes:
            file_path = TEST_FOLDER / name
            if file_path.exists():
                current_hashes[name] = old_hash

    if not previous_hashes:
        print("\nFirst scan completed. Baseline created.")
    else:
        print("\nScan completed. Files compared with previous baseline.")

    baselines[algorithm] = current_hashes
    save_baseline(baselines)


if __name__ == "__main__":
    main()
