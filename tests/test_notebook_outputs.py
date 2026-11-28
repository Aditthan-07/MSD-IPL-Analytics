"""
Integrity test suite for Jupyter Notebook outputs.
Verifies that all 7 notebooks parse as valid JSON, contain non-empty code cell outputs,
and exhibit zero execution errors or tracebacks.
"""

import json
import os
import pytest
import nbformat

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTEBOOKS_DIR = os.path.join(PROJECT_ROOT, "notebooks")

EXPECTED_NOTEBOOKS = [
    "01_the_blueprint.ipynb",
    "02_untold_era_08_to_26.ipynb",
    "03_all_ten_kingdoms.ipynb",
    "04_last_over_ice.ipynb",
    "05_chase_masterclass.ipynb",
    "06_helm_and_gloves.ipynb",
    "07_chepauk_fortress.ipynb"
]

@pytest.mark.parametrize("nb_filename", EXPECTED_NOTEBOOKS)
def test_notebook_json_validity(nb_filename):
    """Verify that each notebook file exists and parses as valid JSON and nbformat v4."""
    nb_path = os.path.join(NOTEBOOKS_DIR, nb_filename)
    assert os.path.exists(nb_path), f"Notebook missing: {nb_filename}"
    
    with open(nb_path, "r", encoding="utf-8") as f:
        nb_obj = json.load(f)
    assert "cells" in nb_obj, f"Missing 'cells' key in {nb_filename}"
    assert "metadata" in nb_obj, f"Missing 'metadata' key in {nb_filename}"
    
    # Read via nbformat
    nb_node = nbformat.reads(json.dumps(nb_obj), as_version=4)
    assert len(nb_node.cells) > 0, f"Notebook has no cells: {nb_filename}"

@pytest.mark.parametrize("nb_filename", EXPECTED_NOTEBOOKS)
def test_notebook_execution_outputs(nb_filename):
    """Verify that executed code cells have outputs and zero error tracebacks."""
    nb_path = os.path.join(NOTEBOOKS_DIR, nb_filename)
    with open(nb_path, "r", encoding="utf-8") as f:
        nb_node = nbformat.read(f, as_version=4)
        
    code_cells = [cell for cell in nb_node.cells if cell.cell_type == "code"]
    assert len(code_cells) > 0, f"No code cells found in {nb_filename}"
    
    total_outputs = 0
    for idx, cell in enumerate(code_cells):
        outputs = cell.get("outputs", [])
        total_outputs += len(outputs)
        
        # Check for execution errors
        for out in outputs:
            out_type = out.get("output_type", "")
            assert out_type != "error", (
                f"Error output found in {nb_filename} (code cell {idx}): "
                f"{out.get('ename', '')} - {out.get('evalue', '')}\\n"
                f"{''.join(out.get('traceback', []))}"
            )
            
    assert total_outputs > 0, f"No executed outputs found in {nb_filename}"
