#!/usr/bin/env python3
"""
FDupes - Find duplicate files
Find and optionally remove duplicate files
"""
import os
import sys
import hashlib
from collections import defaultdict

def hash_file(path):
    with open(path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

def find_duplicates(directory):
    hashes = defaultdict(list)
    
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for f in files:
            if f.startswith('.'):
                continue
            path = os.path.join(root, f)
            try:
                h = hash_file(path)
                hashes[h].append(path)
            except:
                pass
    
    duplicates = {h: paths for h, paths in hashes.items() if len(paths) > 1}
    return duplicates

def main():
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    delete = "--delete" in sys.argv
    
    print(f"Scanning {directory}...")
    dups = find_duplicates(directory)
    
    print(f"\nFound {len(dups)} sets of duplicates:\n")
    
    total_saved = 0
    for h, paths in dups.items():
        print(f"MD5: {h}")
        size = os.path.getsize(paths[0])
        for p in paths:
            print(f"  {p} ({size} bytes)")
        total_saved += size * (len(paths) - 1)
        print()
    
    print(f"Potential space savings: {total_saved / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    main()
