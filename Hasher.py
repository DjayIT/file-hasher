#!/usr/bin/env python3
import argparse
import csv
import hashlib
from datetime import datetime
from pathlib import Path
import sys

def sha256_file(path: Path, chunk_size: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()

def walk_and_hash(root: Path, out_csv: Path) -> Path:
    if not root.exists() or not root.is_dir():
        print(f"Error: directory not found: {root}")
        sys.exit(1)

    rows = []
    for file in sorted(root.rglob("*")):
        if file.is_file():
            try:
                digest = sha256_file(file)
                stat = file.stat()
                rows.append({
                    "path": str(file.relative_to(root)),
                    "size": stat.st_size,
                    "modified_utc": datetime.utcfromtimestamp(stat.st_mtime).isoformat() + "Z",
                    "sha256": digest,
                })
            except Exception as e:
                rows.append({
                    "path": str(file.relative_to(root)),
                    "size": "",
                    "modified_utc": "",
                    "sha256": f"ERROR: {e}",
                })

    # Always write a CSV (even if empty) so users see expected output
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["path", "size", "modified_utc", "sha256"])
        writer.writeheader()
        writer.writerows(rows)

    return out_csv

def main():
    parser = argparse.ArgumentParser(
        description="Compute SHA-256 for files under a directory and write a CSV."
    )
    parser.add_argument("directory", nargs="?", default=".",
                        help="Directory to hash (default: current directory)")
    parser.add_argument("--out", default="hashes.csv",
                        help="Output CSV path (default: hashes.csv)")
    args = parser.parse_args()

    root = Path(args.directory)
    out = Path(args.out)
    out_path = walk_and_hash(root, out)
    print(f"Wrote {out_path.resolve()}")

if __name__ == "__main__":
    main()
