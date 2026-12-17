# Computational reproduction for HEALTH-D-26-00771

A Robust Optimal Control Framework for Healthcare Capacity Planning in Delayed Epidemic Systems

## Input data

The source is the weekly COVID-19 hospital bed occupancy dataset from the Ministry of Health of the Republic of Indonesia, SATUSEHAT Data. The catalog was accessed on 11 December 2026. Download the CSV from the official catalog and save it as `data/bor.csv`.

https://satusehat.kemkes.go.id/data/dataset/80f27e37-4ed9-4f33-a697-9f972bd47383?tab=table

The study workbook contained 5,495 records from 2021–2023 across 34 provinces and a separately reported national series. Keep the original week identifiers and the five original column names. If using an Excel export, save the data worksheet as UTF-8 CSV with comma delimiters. Retain the source occupancy values in percentage units.

The dataset is obtained separately through the provider. The package contains code and instructions. The notebook checks the input schema, row count, keys and value range, and compares a SHA-256 digest of the sorted year, week, geography and BOR values with the digest computed from the analysis snapshot. This digest checks the values used in the analysis independently of original row order or CSV formatting. If a current portal export fails the check, contact the authors for the analysis snapshot or clarification under the applicable access terms.

## Run the experiments

Use Python 3.12. From the extracted package directory:

```sh
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on Linux/macOS or `.venv\Scripts\Activate.ps1` in Windows PowerShell. Then run:

```sh
python -m pip install -r requirements.txt
python run_all.py
```

You can also open `reproduce_section_5.ipynb` in Jupyter with the same environment and execute all cells from the package directory. The reference execution uses the Python solver path. Numba is optional. The notebook specifies the random seed, fitted and fixed parameters, control histories, initial conditions, uncertainty scenarios, solver bounds and optimization settings. The national calibration uses weeks 19–30 of 2021. Weeks 31–37 are used to compute temporal errors.

## Outputs

The notebook writes CSV tables, PNG/PDF figures and a run summary to `DDE_Healthcare_Indonesia_Results/`.

| Manuscript result | Generated output |
|---|---|
| Table 5.1 and Figure 5.1 | Descriptive statistics printed in the data cell and `F01_Observed_Indonesia_BOR` |
| Table 5.2 and Figure 5.2 | `Table_5A_Forecast_Benchmarks.csv` and `F02_BOR_DDE_Fit_Temporal_Holdout` |
| Table 5.3 | `Table_5B_Policy_by_Scenario.csv` and `Table_5C_Robust_Comparison.csv` |
| Figures 5.3–5.6 | `F03_DFE_Local_Stability`, `F04_Five_State_DDE_Policy_Comparison`, `F05_Dual_Control_Schedules`, and `F10_Robust_Optimization_Scenario_Heatmap` |
| Table 5.4 and Figure 5.7 | `Table_5D_Response_Delay_NLP.csv` and `F06_Delay_Threshold_Grid` |
| Table 5.5 and Figures 5.8–5.9 | `Table_5E_Mesh_Refinement.csv`, `Table_5F_Parameter_Holdout.csv`, `F07_Mesh_Convergence`, and `F08_Uncertainty_Stress_Holdout` |
| Figure 5.10 | `Table_5G_Parameter_Profile.csv` and `F09_Parameter_Identifiability_Profile` |
| Table 5.6 and Figure 5.11 | `Table_5H_Profile_Intervention_Sensitivity.csv` and `F11_Profile_Control_Schedules` |

Solver results may vary slightly across systems. The numerical procedures use local optimization under the finite scenarios specified in the notebook.
