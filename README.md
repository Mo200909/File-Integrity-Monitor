# File-Integrity-Monitor


**What it does:** Checks if any files in a folder got changed, added, or deleted.

## How to run it

**Step 1 — Save a snapshot (do this first)**
```
python File_Integrity_Monitor.py baseline .
```

**Step 2 — Check for changes (do this later, anytime)**
```
python File_Integrity_Monitor.py check .
```

## What you'll see
```
[NEW] somefile.txt        → wasn't there before
[MODIFIED] somefile.txt   → contents changed
[DELETED] somefile.txt    → used to be there, now gone
```

## How it works (short version)
1. Hashes every file (like a fingerprint of its contents)
2. Saves those fingerprints to `baseline.json`
3. Later, re-checks fingerprints against that saved file
4. Prints what's different

## Limits
- Only checks file contents, not permissions
- You have to run `check` yourself — it doesn't watch automatically
- Big files get loaded fully into memory (fine for small stuff)

## What I learned
- Dict `{}` vs list `[]` — dicts for key-value lookups
- Indentation = scope in Python
- PowerShell needs `&` before a quoted file path
