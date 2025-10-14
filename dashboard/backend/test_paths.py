#!/usr/bin/env python3
"""Test config paths"""
import os
from pathlib import Path
from config.config import Config

print("="*60)
print("PATH DIAGNOSTICS")
print("="*60)

print(f"\nCurrent working directory: {os.getcwd()}")
print(f"\nConfig.DATA_PROCESSED: {Config.DATA_PROCESSED}")
print(f"Exists: {Config.DATA_PROCESSED.exists()}")
print(f"Absolute: {Config.DATA_PROCESSED.absolute()}")

# Check parent directories
data_dir = Config.DATA_PROCESSED.parent
print(f"\nParent (data/): {data_dir}")
print(f"Exists: {data_dir.exists()}")

base = data_dir.parent
print(f"\nBase DIR: {base}")
print(f"Exists: {base.exists()}")

if Config.DATA_PROCESSED.exists():
    files = os.listdir(Config.DATA_PROCESSED)
    csv_files = [f for f in files if f.endswith('.csv')]
    print(f"\nCSV files in DATA_PROCESSED:")
    for f in csv_files:
        file_path = Config.DATA_PROCESSED / f
        size = file_path.stat().st_size / (1024*1024)  # MB
        print(f"  - {f} ({size:.2f} MB)")
else:
    print(f"\n❌ ERROR: {Config.DATA_PROCESSED} does not exist!")

    # Try to find where data actually is
    print("\nSearching for data directory...")
    backend_dir = Path(__file__).parent
    print(f"Backend dir: {backend_dir}")

    # Go up levels
    for i in range(1, 4):
        check_path = backend_dir.parents[i-1] / 'data' / 'processed'
        print(f"  Checking: {check_path} -> Exists: {check_path.exists()}")
