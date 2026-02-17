#!/usr/bin/env python3

import subprocess
import sys
import time

CLANG = "clang-21"

def measure_command_duration(cmd):
    start_time = time.perf_counter()
    subprocess.run(cmd, text=True, check=True)
    end_time = time.perf_counter()    
    duration = end_time - start_time
    return duration

if __name__ == "__main__":
    command = [CLANG, "-fsyntax-only", "-I./Inputs/"]
    # Check that using macros to generate less code than in the baseline
    # doesn't take more time than the baseline.
    baseline_duration = measure_command_duration(command + ["get_diagnostic_severity-baseline.c"])
    map_duration = measure_command_duration(command + ["get_diagnostic_severity-map.c"])
    manual_duration = measure_command_duration(command + ["get_diagnostic_severity-manual_macro_invocation.c"])
    print(f"baseline = {baseline_duration}, map = {map_duration}, manual = {manual_duration}")
    has_failures = False
    if map_duration > baseline_duration:
        has_failures = True
    if manual_duration > baseline_duration:
        has_failures = True
    if has_failures:
        print("*** perf regression ***")
    sys.exit(1 if has_failures else 0)
