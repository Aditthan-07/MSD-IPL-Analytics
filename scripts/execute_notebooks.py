"""
Automated notebook execution runner.
Executes all notebooks in-place via nbconvert and logs status.
"""

import os
import subprocess
import sys
import time

NOTEBOOKS = [
    "01_the_blueprint.ipynb",
    "02_untold_era_08_to_26.ipynb",
    "03_all_ten_kingdoms.ipynb",
    "04_last_over_ice.ipynb",
    "05_chase_masterclass.ipynb",
    "06_helm_and_gloves.ipynb",
    "07_chepauk_fortress.ipynb"
]

def execute_notebooks():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    nb_dir = os.path.join(base_dir, "notebooks")
    
    print("=" * 70)
    print("MSD-IPL-Analytics: Autonomous Notebook Execution Pipeline")
    print("=" * 70)
    
    all_success = True
    for nb in NOTEBOOKS:
        nb_path = os.path.join(nb_dir, nb)
        if not os.path.exists(nb_path):
            print(f"[ERROR] Notebook not found: {nb}")
            all_success = False
            continue
            
        print(f"Executing: {nb}...")
        start_time = time.time()
        cmd = [
            sys.executable, "-m", "jupyter", "nbconvert",
            "--to", "notebook",
            "--execute",
            "--inplace",
            "--ExecutePreprocessor.timeout=300",
            nb_path
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        elapsed = time.time() - start_time
        
        if res.returncode == 0:
            print(f"  [SUCCESS] {nb} executed in {elapsed:.2f}s")
        else:
            print(f"  [FAILED] {nb} execution error:")
            print(res.stderr)
            all_success = False
            
    print("=" * 70)
    if all_success:
        print("All notebooks executed successfully.")
    else:
        print("Notebook execution encountered failures.")
    return all_success

if __name__ == "__main__":
    success = execute_notebooks()
    sys.exit(0 if success else 1)
