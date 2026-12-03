# FileWatch – File Integrity Monitor

FileWatch is a Python-based file integrity monitoring tool developed as part of my cybersecurity internship with SkillMe.

The project demonstrates how cryptographic hashing can be used to monitor files and identify changes that may affect their integrity.

## Features

### Week 1: File Hashing
- Calculates file hashes using SHA-256 and SHA-1.
- Allows users to select a hashing algorithm.
- Uses chunk-based file reading to process files efficiently.
- Demonstrates how even a small change in file content produces a different hash.

### Week 2: File Integrity Monitoring
- Recursively scans folders and subfolders.
- Generates a snapshot of file paths and their hashes.
- Saves file hash snapshots as a baseline in `baseline.json`.
- Compares current file states against a saved baseline.
- Detects and reports:
  - Added files
  - Modified files
  - Deleted files

### Automated Testing
- Includes six automated tests written with `pytest`.
- Tests hashing, recursive scanning, file change detection, and baseline saving/loading.

## Technologies Used
- Python
- SHA-256 and SHA-1
- JSON
- Pytest
- Git and GitHub

## How to Run

Clone the repository:

```bash
git clone https://github.com/Mareeposa/sha256-file-integrity-monitor.git
cd sha256-file-integrity-monitor
```

Run the baseline command:

```bash
python file_monitor.py baseline
```

Check for file changes:

```bash
python file_monitor.py check
```

## Running the Tests

Install pytest:

```bash
python -m pip install pytest
```

Run the automated tests:

```bash
python -m pytest -v
```

## Ethical Considerations

FileWatch is an educational cybersecurity project. It should only be used to monitor files and directories that you own or have explicit permission to access.

## Learning Outcomes

Through this project, I have gained practical experience with cryptographic hashing, file integrity monitoring, Python file handling, JSON-based data storage, recursive directory scanning, and automated testing.