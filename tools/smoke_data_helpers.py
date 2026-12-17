"""Run only two existing data helpers; do not import the training dependency stack.

AST extraction intentionally excludes top-level imports and other functions.
This checks helper behavior with installed numpy/pandas, not full pipeline import.
"""
import ast
import json
from pathlib import Path
import platform
import tempfile

import numpy as np
import pandas as pd


def main():
    source = Path(__file__).resolve().parents[1] / '2. Supervised learning_modeling/supervised_pipeline.py'
    names = {'load_and_clean_data', 'generate_labels'}
    parsed = ast.parse(source.read_text())
    selected = [node for node in parsed.body if isinstance(node, ast.FunctionDef)
                and node.name in names]
    if {node.name for node in selected} != names or len(selected) != 2:
        raise RuntimeError('Expected exactly two data helper definitions')
    namespace = {'np': np, 'pd': pd}
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(source), 'exec'), namespace)
    with tempfile.TemporaryDirectory() as directory:
        csv = Path(directory) / 'synthetic.csv'
        csv.write_text('runtimeMinutes,startYear,avg_rating\n90,2000,1\n\\N,bad,3\n110,2010,\n')
        cleaned = namespace['load_and_clean_data'](csv)
        np.testing.assert_allclose(cleaned['runtimeMinutes'], [90,100,110])
        np.testing.assert_allclose(cleaned['startYear'], [2000,2005,2010])
        # Pass only rated rows to avoid mutating a view in the original helper.
        labelled = namespace['generate_labels'](cleaned.dropna(subset=['avg_rating']).copy())
        if labelled['label'].tolist() != [0,1]:
            raise AssertionError('Unexpected labels')
        csv.write_text('runtimeMinutes,startYear,avg_rating\n\\N,\\N,3\n')
        all_missing = namespace['load_and_clean_data'](csv)
        if not all_missing[['runtimeMinutes','startYear']].isna().all().all():
            raise AssertionError('Expected all-missing columns to remain missing')
    return {'data_kind':'synthetic','python':platform.python_version(),
            'numpy':np.__version__,'pandas':pd.__version__,
            'scope':'AST-extracted existing data helpers only; not full pipeline import',
            'checks_passed':3,'cleaned_runtime':[float(x) for x in cleaned['runtimeMinutes']],
            'cleaned_year':[float(x) for x in cleaned['startYear']],
            'labels':labelled['label'].tolist(),
            'all_missing_columns_remain_missing':True,
            'full_dependency_install_verified':False}


if __name__ == '__main__':
    print(json.dumps(main(),indent=2))
