import hashlib
import os
import json
import sys

BASELINE_FILE = 'baseline.json'

def hash_file(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()

def scan(directory):
    hashes = {}
    for root, _, files in os.walk(directory):
        for name in files:
            path = os.path.join(root, name)
            hashes[path] = hash_file(path)
    return hashes

def save_baseline(directory):
    hashes = scan(directory)
    with open(BASELINE_FILE, "w") as f:
        json.dump(hashes, f, indent=2)
    print("Baseline saved.")

def check(directory):
    if not os.path.exists(BASELINE_FILE):
        print(f"No {BASELINE_FILE} found. Run 'baseline' first.")
        return
    with open(BASELINE_FILE) as f:
        old = json.load(f)
    new = scan(directory)

    for path, old_hash in old.items():
        if path not in new:
            print(f"[DELETED] {path}")
        elif new[path] != old_hash:
            print(f"[MODIFIED] {path}")

    for path in new:
        if path not in old:
            print(f"[NEW] {path}")


# ENTRY POINT: validate arguments, then run the chosen mode
if len(sys.argv) != 3 or sys.argv[1] not in ("baseline", "check"):
    print("Usage: python File_Integrity_Monitor.py baseline|check <directory>")
    sys.exit(1)

mode, directory = sys.argv[1], sys.argv[2]

if mode == "baseline":
    save_baseline(directory)
elif mode == "check":
    check(directory)