#!/usr/bin/env python3
"""Shim: the tightening guard lives in deslop_facts.py (`deslop_facts.py verify <before> <after>`).
This file keeps `deslop_verify.py <before> <after> [flags]` and `import deslop_verify` working."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deslop_facts import *  # noqa: E402,F401,F403
from deslop_facts import DEFAULT_FLOOR, configured_floor, fact_set, prune_receipts, verify, verify_main  # noqa: E402,F401

main = verify_main

if __name__ == "__main__":
    for _stream in (sys.stdout, sys.stderr):  # a cp1252 console or pipe on Windows cannot print every line
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(verify_main())
