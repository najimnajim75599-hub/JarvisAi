#!/usr/bin/env python
import sys
import traceback

try:
    print("Starting Jarvis AI Assistant...", flush=True)
    import main
except Exception as e:
    print(f"ERROR: {e}", flush=True)
    traceback.print_exc()
    sys.exit(1)
