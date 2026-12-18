#!/usr/bin/env python3
"""Run the MakeFun entry tests."""
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "unittest", "test_main", "-v"],
    cwd=r"C:\Users\kz998\Desktop\MakeFun4B\work\u-geanvitor1-cat-s-out-of-office-aa7fccc5\bot",
    capture_output=True,
    text=True,
)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)