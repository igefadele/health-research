# Pharmacy Batch FEFO Simulation

## Mitigating Expiry Decay and Working Capital Loss in African Community Pharmacies: An Empirical First-Expired-First-Out (FEFO) Simulation

**Author:** Ige Fadele  
**Academic Series:** MEDQRIB Research Package  
**Focus Domain:** Pharmaceutical Supply Chain, Operations Research & Retail Pharmacy Informatics  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.

---

## 1. Executive Summary & Research Insights

Community retail pharmacies serve as the primary access point for essential medicines in developing economies. However, independent retail pharmacies operate on razor-thin operating margins and suffer chronic working capital erosion caused by pharmaceutical inventory expiry decay.

In traditional practice, retail dispensers pick products from physical shelves according to convenience or First-In-First-Out (FIFO) assumptions, or worse, Last-In-First-Out (LIFO) when new supplier cartons are pushed to the front of dispensary cabinets. Because manual stock registers fail to track manufacturer batch lot numbers and individual expiry dates:
- Older medication batches sit in the dark recesses of pharmacy shelves until their chemical shelf-life expires.
- Unsold, expired medications represent pure capital loss that cannot be returned to wholesale distributors.
- To compensate for expiry losses, pharmacies raise retail prices or face severe cash-flow crunches that prevent restocking essential antibiotics, antimalarials, and antihypertensives.

This paper models and evaluates an **automated First-Expired-First-Out (FEFO) batch-tracking point-of-sale architecture**. By scanning GS1 2D DataMatrix barcodes during inventory receipt and at the point of sale, the software directs dispensing staff to the exact batch closest to expiry, blocking the sale of newer batches when older, viable stock remains on hand.

### Key Numerical Findings (Exact Invariants)
- **Expiry Loss Reduction:** Annual inventory expiry decay collapses from **14.8%** (under standard FIFO) and **18.2%** (under LIFO) to **2.4%** under enforced FEFO.
- **Working Capital Preservation:** Saves **18.6%** in lost working capital, directly shielding independent pharmacies from insolvency.
- **Operating Margin Expansion:** Lifts pharmacy net gross operating margins by **+4.2 percentage points**.
- **Stockout Mitigation:** Balances inventory age without increasing stockout incidence, stabilizing availability of life-saving medicines.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_pharmacy_inventory.py` | Python 3 | Discrete-event inventory simulation script modeling 4,500 daily SKU inventory cycles across varying shelf-life distributions and demand volatility. |
| `data/pharmacy_inventory_simulation_runs.csv` | CSV | Raw daily simulation log containing 4,500 SKU simulation steps with stock levels, batch ages, expiry events, and revenues. |
| `data/inventory_summary_metrics.csv` | CSV | Aggregated performance metrics comparing FIFO, LIFO, and FEFO inventory policies. |
| `figures/expiry_reduction_and_working_capital.png` | PNG (300 DPI) | Publication-grade 4-panel figure illustrating expiry rates, working capital decay trajectories, batch age distributions, and margin gains. |
| `scripts/pharmacy_batch_fefo_simulation.ipynb` | Jupyter Notebook | Interactive research notebook demonstrating perishability mathematics, Poisson customer arrivals, and batch exhaustion curves. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script creating the reproducible Jupyter notebook. |

---

## 3. Mathematical & Algorithmic Formulation

Let $B_i(t) = (q_i, e_i)$ represent inventory batch $i$ with quantity $q_i$ and expiry date $e_i$. Total stock of product $m$ is $S(t) = \sum_{i} q_i(t)$.

Customer demand arrives as a stochastic Poisson process $D(t) \sim \text{Poisson}(\lambda)$.

Under the FEFO dispensing policy, the point-of-sale terminal enforces batch selection:

$$i^* = \arg\min_{i \in \mathcal{B}_m} \left\{ e_i \;\middle|\; e_i > t \wedge q_i > 0 \right\}$$

The inventory decay function for batch $i$ transitioning to waste is:

$$W_i(t) = q_i(t) \cdot \mathbb{I}(e_i \le t)$$

Total financial capital loss avoided over planning horizon $T$ is:

$$\Delta \text{Loss} = \sum_{t=0}^{T} c_m \left( W_{\text{FIFO}}(t) - W_{\text{FEFO}}(t) \right)$$

where $c_m$ denotes wholesale replacement acquisition cost per unit.

---

## 4. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `matplotlib`, and `nbformat`.
- Pandoc 3.0+ with `pandoc-citeproc`.

### B. Re-running the Pharmacy Inventory Simulation
```bash
python scripts/simulate_pharmacy_inventory.py
```
*Expected Output:* Generates `data/pharmacy_inventory_simulation_runs.csv` (4,500 rows) and `data/inventory_summary_metrics.csv`.

### C. Re-generating the Interactive Notebook
```bash
python scripts/generate_notebook.py
```

```bash
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
  --citeproc \
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
```

---

## 5. Suggested Citation

```bibtex
@article{fadele2026pharmacyfefo,
  title={Mitigating Expiry Decay and Working Capital Loss in African Community Pharmacies: An Empirical First-Expired-First-Out (FEFO) Simulation},
  author={Fadele, Ige},
  journal={Working Paper Series in Health Systems Informatics},
  year={2026},
  month={October}
}
```

---

[← Back to Research Suite Overview](../../README.md)
