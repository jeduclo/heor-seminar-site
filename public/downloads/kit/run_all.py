"""Rebuilds the datasets, runs all six labs and rebuilds the workbooks and templates.

Run from this folder:   python run_all.py
"""
import subprocess
import sys

steps = [
    "generator/make_data.py",
    "code/lab1_screening.py",
    "code/lab2_trial_statistics.py",
    "code/lab3_economics.py",
    "code/lab4_pico_and_gaps.py",
    "code/lab5_dissemination.py",
    "code/lab6_proposal_and_ai_qc.py",
    "code/make_workbooks.py",
    "code/make_templates.py",
]
for s in steps:
    print(f"\n=== {s} ===", flush=True)
    subprocess.run([sys.executable, s], check=True)
print("\nDone. See the outputs, excel and templates folders.")
