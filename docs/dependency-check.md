# Dependency and data-helper check — 2026-12-17

AI-assisted verification against main commit
`0e3f032b93f44c9cafc0eb5aa5c2f53147449f52`.
Original requirements, pipeline source, datasets, metrics and contributor credits
are unchanged. This documents blockers rather than certifying a working training environment.

## Installation feasibility

Two pip dry runs were executed; no packages were installed. Both exited 1.
The full command and actual output are retained in dependency-check-results.json.

1. Python 3.12.16, wheel-only resolution of requirements.txt stopped at
   `numpy==1.23.5`: no matching distribution for this interpreter/environment.
   This does not establish that a Python 3.9 installation fails for this reason,
   and source builds were not attempted.
2. Resolving only the two existing pins `transformers==4.40.1` and
   `tokenizers==0.15.1` reproduced a direct dependency conflict. Pip reported that
   transformers 4.40.1 requires `tokenizers>=0.19,<0.20`, which excludes 0.15.1.
   Changing the Python version alone cannot satisfy that pair of constraints.

```bash
python3 -m pip install --dry-run --ignore-installed --only-binary=:all: --disable-pip-version-check --retries 0 --timeout 15 -r requirements.txt
python3 -m pip install --dry-run --ignore-installed --only-binary=:all: --disable-pip-version-check --retries 0 --timeout 15 transformers==4.40.1 tokenizers==0.15.1
```

Do not treat an individual pin adjustment as a validated fix. A follow-up should
resolve the complete environment in isolation, run import/data-helper checks,
and record all resulting versions before proposing a replacement requirements file.
No full dependency environment, model run or report metric reproduction passed here.

## Small independent execution

From the repository root, in an environment with numpy and pandas available:

```bash
python3 tools/smoke_data_helpers.py
```

The script extracts the unchanged `load_and_clean_data` and `generate_labels`
function definitions using AST, and executes those functions with real numpy and
pandas. It deliberately does not import the entire pipeline, stub its ML libraries,
load model files, generate embeddings or train models. It uses a temporary synthetic
CSV, so it does not read or overwrite original project data or caches.

Actual environment: Python 3.12.16, numpy 2.3.5, pandas 2.2.3. These are the
available subset versions, **not** the project's pinned environment or a proposed
replacement environment. Exit code 0; three checks passed:

- Numeric cleanup/imputation: runtimes [90, 100, 110], years [2000, 2005, 2010].
- Integer ratings [1, 3] produce labels [0, 1]. Fractional-rating behavior is not tested.
- All-missing numeric columns remain missing, demonstrating an unresolved input
  precondition rather than successful imputation.

The run emitted a pandas replace-downcasting FutureWarning and NumPy empty-slice
RuntimeWarnings in the all-missing case. These are not suppressed by this script.
See data-helper-smoke-results.json for actual output. Further validation should
reject or explicitly handle all-missing columns before feature assembly; this
check does not change the original preprocessing or its model semantics.
