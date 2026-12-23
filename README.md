# HiBSO — Hierarchical Broken-Spline Operator (Code Ocean & Reviewer Release)

Self-contained, **offline-reproducible** repository for **HiBSO**, ready for **Code Ocean** import (`Import from Git`) and direct reviewer testing via Jupyter notebooks.

> No restricted/private clinical data (`INT1–INT24`), no manuscript files, and no absolute local paths are included. Every file is strictly under **90 MB**.

## Repository Layout

```text
├── environment/
│   ├── Dockerfile                 # Python 3.10-slim + apt build deps + pinned Python packages
│   └── requirements.txt           # Includes jupyter, nbconvert, ipykernel, reportlab, openpyxl
├── data/
│   ├── README_DATA.md             # Full provenance, licenses, and SHA-256 checksums
│   ├── sample_synthetic_3cavity.npz      # 3-cavity irregular domain benchmark (step + smooth null)
│   ├── sample_visium_brca1/              # 10x Visium BRCA1 Block A Section 1 + pathologist labels
│   ├── external_her2st/                  # HER2+ breast cancer (8 patients) + labeled coords
│   ├── external_xenium_brca_rep1/        # 10x Xenium FFPE BRCA Rep1 matrix, cells & cell types
│   ├── external_dlpfc/                   # Human DLPFC Visium (12 sections, 3 donors) + layers
│   ├── gse300147_processed/              # Preprocessed HNSCC Visium (18 .npz files)
│   └── external_colorectal_meta/         # Visium HD CRC P2 metadata, coords & labels (CC0)
└── code/
    ├── run                        # Master Code Ocean offline entrypoint (chmod +x)
    ├── pyproject.toml
    ├── hibso/                     # Core HiBSO V8 package
    ├── notebooks/
    │   ├── 01_run_hibso_on_any_sample.ipynb   # Run HiBSO on any bundled or custom dataset
    │   └── 02_benchmark_and_results.ipynb     # Live mini-benchmark + verified benchmark dashboard
    ├── scripts/                   # hibso_run_case.py, run_smoke_test.py, build_pdf_report.py, ...
    ├── results_benchmarks/        # Verified benchmark CSV/JSON tables (v8_phase12, v8_phase3, v7_audit)
    ├── manifests/                 # External validation SHA-256 manifest
    ├── results_registry/          # Consolidated metrics registry JSON
    ├── docs/HIBSO_USER_MANUAL.md  # Detailed CLI & custom-data guide
    └── tests/                     # Offline pytest suite
```

## Quickstart 1 — Reviewer Interactive Notebooks

Launch Jupyter from `code/notebooks/`:

1. **`01_run_hibso_on_any_sample.ipynb`** — Choose any bundled preset (`'visium_brca1'`, `'synthetic_step'`, `'synthetic_null'`, `'her2st_A1'`, `'dlpfc_151673'`) or set `DATASET_PRESET = 'custom'` to run HiBSO on your own `.h5ad`, Visium `.h5`, or `coords.csv` + `expr.csv`. Produces structured metrics, conformal trust badge, spatial `J0` / `Z_GCIE` / `TFCE-FWER` plots, GoF axes, and top-ranked edges.
2. **`02_benchmark_and_results.ipynb`** — Runs a live reproducible mini-benchmark (`Synthetic_3Cavity_Step`, `Synthetic_3Cavity_Null`, `her2st_A1`) and visualizes all verified benchmark results: ADMM solver equivalence, unified conformal abstention across null regimes, `HiBSO-Calibrate` donor-level Wilcoxon–Holm tests, 8-patient `her2st` comparison, and `B = 499` real-tissue TFCE/cluster outputs.

## Quickstart 2 — Code Ocean / Offline Batch Run

```bash
./code/run
```

Auto-detects `/code`, `/data`, `/results` on Code Ocean (or uses local `data/` and `results/`). Runs the smoke test, full offline `pytest`, synthetic 3-cavity step & smooth-null, public Visium BRCA1, and generates `HiBSO_Execution_Report.pdf` + `sha256_manifest.json`.
# HiBSO_CodeOcean
