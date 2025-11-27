#!/usr/bin/env python3
"""
tools/clean_examples_jsonl.py
Conservative cleaner for common JSONL problems:
 - trailing garbage after the final '}' on a line
 - concatenated objects on a line like: {...}{...}
Writes output to data/examples.cleaned.jsonl and leaves original untouched.
Usage:
    python tools/clean_examples_jsonl.py data/examples.jsonl
"""
import sys, json
from pathlib import Path

def try_load(s):
    try:
        return json.loads(s)
    except Exception:
        return None

def split_concatenated(line):
    # split on '}{' boundary and try to fix
    parts = []
    # If line contains '}{', split and try to re-add braces
    if '}{' not in line:
        return None
    fragments = line.split('}{')
    for i, frag in enumerate(fragments):
        if i == 0:
            candidate = frag + '}'
        elif i == len(fragments)-1:
            candidate = '{' + frag
        else:
            candidate = '{' + frag + '}'
        if try_load(candidate) is None:
            return None  # bail if any part not JSON
        parts.append(candidate)
    return parts

def clean_file(path):
    p = Path(path)
    if not p.exists():
        print("File not found:", p)
        return 1
    out_path = p.with_name(p.stem + '.cleaned.jsonl')
    lines = p.read_text(encoding='utf-8').splitlines()
    cleaned = []
    problems = []
    for i, line in enumerate(lines, start=1):
        s = line.strip()
        if not s:
            # skip empty lines
            continue
        # Try direct load
        if try_load(s) is not None:
            cleaned.append(s)
            continue
        # Try trimming after last '}'
        if '}' in s:
            last = s.rfind('}')
            candidate = s[:last+1]
            if try_load(candidate) is not None:
                cleaned.append(candidate)
                print(f"Line {i}: trimmed trailing garbage after last '}}'")
                continue
        # Try splitting concatenated objects like '}{'
        parts = split_concatenated(s)
        if parts:
            cleaned.extend(parts)
            print(f"Line {i}: split concatenated objects into {len(parts)} lines")
            continue
        # Could not fix automatically
        problems.append((i, s[:200]))
    # write cleaned file
    out_path.write_text("\n".join(cleaned), encoding='utf-8')
    print(f"\nWrote cleaned file: {out_path}  (entries: {len(cleaned)})")
    if problems:
        print("\nCould not automatically fix these lines (showing prefix):")
        for ln, prefix in problems:
            print(f"  Line {ln}: {prefix!r}")
        print("\nPlease open the original and edit those lines manually.")
    else:
        print("\nNo remaining problems detected.")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python tools/clean_examples_jsonl.py path/to/examples.jsonl")
        raise SystemExit(2)
    raise SystemExit(clean_file(sys.argv[1]))

