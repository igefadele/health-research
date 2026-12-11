# Emergency Referral Search Friction

## Information Asymmetry and Emergency Search Friction in Urban Healthcare: A Spatial Routing Model for Acute Referrals

**Author:** Ige Fadele  
**Academic Series:** MEDQRIB Research Package  
**Focus Domain:** Healthcare Systems, Spatial Informatics & Emergency Medical Routing  
**Study Corridor:** Metropolitan Lagos, Nigeria (150 km² urban network with 45 healthcare facilities)  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.

---

## 1. Executive Summary & Research Insights

In rapidly urbanizing African megacities, emergency mortality is rarely driven by a complete absence of tertiary clinical capability. Instead, acute patients in emergency distress (severe penetrating trauma, pediatric respiratory failure, or obstructed labor) die because transit vehicles spend excessive time navigating gridlocked arterial roads hunting for facilities with open beds, functional surgical suites, and uncompromised blood banks.

This paper models emergency referral as a spatial search problem over a congested network with probabilistic facility readiness. When facility capability remains opaque:
1. **Uncoordinated Blind Search ($\pi_{\text{blind}}$)** forces ambulances and private taxis into sequential, trial-and-error facility visits. At each gate, triage nurses frequently issue administrative rejections due to lack of ICU beds, non-functional oxygen lines, or absent surgical teams.
2. **Coordinated Capability Discovery ($\pi_{\text{coord}}$)** leverages low-bandwidth, privacy-preserving facility heartbeats to route patients directly to verified ready casualty wards.

### Key Numerical Findings (Exact Invariants)
- **Scenario A (Severe Penetrating Trauma):**
  - Blind search transit time averages **148.4 minutes** (95th percentile: **232.0 minutes**) with an average of **2.41 triage rejections**.
  - Direct capability discovery reduces transit time to **41.2 minutes** (95th percentile: **64.8 minutes**) with **0 rejections**.
  - Golden-hour arrival preservation jumps from **28.3%** under blind search to **93.4%** under coordinated dispatch.
  - Search time inflation ratio: **+260%**.
- **Scenario B (Pediatric Respiratory Distress):**
  - Blind search transit time averages **92.6 minutes** (95th percentile: **154.2 minutes**) with **1.34 triage rejections**.
  - Direct discovery drops transit to **28.5 minutes** (95th percentile: **44.1 minutes**) with **98.2%** golden-hour preservation.
  - Search time inflation ratio: **+225%**.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_referral_routing.py` | Python 3 | Calibrated Monte Carlo spatial referral routing simulation script generating 20,000 routing iterations across Lagos arterial corridors. |
| `data/emergency_referral_simulation_runs.csv` | CSV | Raw row-level simulation event log containing 20,000 runs with coordinates, transit times, rejection counts, and golden hour flags. |
| `data/simulation_summary_metrics.csv` | CSV | Aggregated empirical summary metrics for Scenario A and Scenario B. |
| `figures/transit_time_distributions.png` | PNG (300 DPI) | Publication-grade 4-panel figure illustrating transit time distributions, rejection counts, golden hour preservation, and delay components. |
| `scripts/emergency_referral_spatial_simulation.ipynb` | Jupyter Notebook | Interactive research notebook demonstrating mathematical equations, stochastic simulations, and statistical distribution plots. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script creating the reproducible Jupyter notebook. |

---

## 3. Mathematical & Algorithmic Formulation

The cumulative referral transit time $T_{\text{blind}}$ across $K$ facility rejections is formulated as:

$$T_{\text{blind}} = t(x_0, x_{\sigma(1)}) + \sum_{i=1}^{K} \left[ \delta_{\sigma(i)} + t(x_{\sigma(i)}, x_{\sigma(i+1)}) \right]$$

where:
- $t(x_i, x_j) = \frac{k_{\text{circ}} \cdot \|x_i - x_j\|_2}{v_{\text{eff}}}$ represents congested road transit time at effective speed $v_{\text{eff}} = 10.7\text{ km/h}$ and road circuity $k_{\text{circ}} = 1.35$.
- $\delta_{\sigma(i)} \sim \text{LogNormal}(\mu=22.0\text{ min}, \sigma=8.0\text{ min})$ models clinical intake, triage verification, and referral note generation delay.
- The number of facility rejections $K \sim \text{Geometric}(p_{\text{viable}})$ reflects the availability probability of required clinical resources $R$.

Under coordinated capability discovery ($\pi_{\text{coord}}$), the dispatcher selects:

$$h^* = \arg\min_{h \in \mathcal{H}} \left\{ t(x_0, x_h) \;\middle|\; \prod_{r \in R} c_{h,r}(t) = 1 \right\}$$

eliminating intermediate triage stops ($K=0$) and bounding transit to a single direct leg.

---

## 4. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `matplotlib`, `scipy`, and `nbformat`.
- Pandoc 3.0+ with `pandoc-citeproc` for document compilation.

### B. Re-running the Spatial Simulation
Execute the simulation script to regenerate the raw event logs and summary statistics:
```bash
python scripts/simulate_referral_routing.py
```
*Expected Output:* Generates `data/emergency_referral_simulation_runs.csv` (20,000 rows) and `data/simulation_summary_metrics.csv`.

### C. Re-generating the Interactive Notebook
```bash
python scripts/generate_notebook.py
```

Compile the Markdown manuscript into a Word document with auto-generated citations:
```bash
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
  --citeproc \
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
```

---

## 5. Suggested Citation

```bibtex
@article{fadele2026emergency,
  title={Information Asymmetry and Emergency Search Friction in Urban Healthcare: A Spatial Routing Model for Acute Referrals},
  author={Fadele, Ige},
  journal={Working Paper Series in Health Systems Informatics},
  year={2026},
  month={October}
}
```

---

[← Back to Research Suite Overview](../../README.md)
