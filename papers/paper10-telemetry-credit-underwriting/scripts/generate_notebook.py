#!/usr/bin/env python3
"""
generate_notebook.py
Builds the Jupyter research notebook for:
Lending Against Operational Telemetry: Algorithmic Working Capital Underwriting for Fragmented Private Healthcare Providers
"""

import os
import nbformat as nbf

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
NOTEBOOK_PATH = os.path.join(OUTPUT_DIR, "telemetry_credit_underwriting_simulation.ipynb")

def build_notebook():
    nb = nbf.v4.new_notebook()
    cells = []
    
    # Title & Metadata
    cells.append(nbf.v4.new_markdown_cell("""# Algorithmic Working Capital Underwriting for Fragmented Private Healthcare Providers
### Operational Telemetry, Multi-Stream Adversarial Verification, and Dynamic Revenue-Contingent Debt Recovery
**Author:** Ige Fadele  
**Academic Discipline:** Healthcare Finance, Financial Technology & Applied Economics  
**Date:** October 2026  

---

## 1. Research Overview & Problem Formulation

Private primary healthcare clinics and independent community pharmacies deliver over 60% of outpatient consultations in urban sub-Saharan Africa [@kruk2018high]. Despite high clinical utilization, these micro-enterprises operate under severe credit rationing [@stiglitz1981credit; @beck2005financial]. 

Commercial banking relies on physical collateral (titled urban land deeds) to overcome adverse selection and moral hazard [@bester1985screening; @berger1998economics]. However, primary healthcare providers rarely own titled commercial property. Furthermore, their financial statements are largely informal, precluding conventional balance-sheet underwriting [@berger2006lines; @deyoung2008effectiveness].

This research models an algorithmic underwriting framework that substitutes physical collateral with verified high-frequency operational telemetry extracted from clinical and pharmacy software systems [@berg2020rise; @frost2019bigtech]."""))

    # Mathematical Formulation
    cells.append(nbf.v4.new_markdown_cell("""## 2. Mathematical Formulation: Health Credit Score (HCS)

We formalize provider telemetry across three continuous operational vectors for provider $i$ at day $t$:

1. **Cashflow Vector $\mathbf{x}_{\\text{cash}, i}(t)$:**
   $$\\Phi_{\\text{cash}}(R_i, V_i) = 100 \\cdot \\left[ \\frac{1}{1 + e^{-\\alpha (\\bar{R}_i - R_{\\text{med}})}} \\right] \\cdot \\exp(-\\beta \\cdot V_i)$$
   where $\\bar{R}_i$ is the rolling mean revenue, $R_{\\text{med}}$ is the regional revenue median, and $V_i$ is the 30-day coefficient of variation.

2. **Inventory Turnover Vector $\\mathbf{x}_{\\text{inv}, i}(t)$:**
   $$\\Phi_{\\text{inv}}(\\theta_i, S_i) = 100 \\cdot \\min\\left(1.0, \\frac{\\theta_i}{\\theta_{\\text{target}}}\\right) \\cdot (1 - S_i)$$
   where $\\theta_i$ is annual inventory turnover and $S_i$ is essential stockout incidence.

3. **Clinical Operational Vector $\\mathbf{x}_{\\text{clin}, i}(t)$:**
   $$\\Phi_{\\text{clin}}(E_i, O_i) = 50 \\cdot \\left( \\frac{\\bar{E}_i}{E_{\\text{benchmark}}} \\right) + 50 \\cdot \\left( \\frac{\\bar{O}_i}{O_{\\text{target}}} \\right)$$
   capturing daily registered outpatient encounters $E_i$ and bed occupancy $O_i$.

4. **Composite Score & Adversarial Penalty:**
   $$\\text{HCS}_i(t) = w_1 \\Phi_{\\text{cash}} + w_2 \\Phi_{\\text{inv}} + w_3 \\Phi_{\\text{clin}} - \\Psi_{\\text{fraud}}(t)$$
   where $\\Psi_{\\text{fraud}}$ is derived from a 3-way reconciliation engine comparing point-of-sale claims against wholesale supplier invoices and banking settlement webhooks [@chod2020financing; @babich2020distributed]."""))

    # Setup Code Cell
    cells.append(nbf.v4.new_code_cell("""import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# Load pre-simulated empirical cohort data
runs_df = pd.read_csv("../data/underwriting_simulation_runs.csv")
summary_df = pd.read_csv("../data/underwriting_summary_metrics.csv")
print(f"Loaded simulation data: {len(runs_df)} provider trajectories across 24 operating months.")
summary_df"""))

    # Summary Analysis Cell
    cells.append(nbf.v4.new_markdown_cell("""## 3. Comparative Underwriting Model Performance

The simulated cohort of 250 providers comprises:
- 100 Tier 1 Small Retail Chemists (annual revenue: $20,000-$50,000)
- 100 Tier 2 Medium Community Pharmacies & Primary Clinics (annual revenue: $50,000-$150,000)
- 50 Tier 3 Secondary Inpatient Hospitals (annual revenue: $150,000-$500,000)

We evaluate three underwriting paradigms over 730 days under realistic macroeconomic shocks (currency devaluation, supply-chain bottlenecks, and malaria seasonality)."""))

    # Code Cell: Performance Breakdown
    cells.append(nbf.v4.new_code_cell("""# Display aggregated benchmark metrics
summary_df.set_index('Underwriting Model')"""))

    # Code Cell: Visualization
    cells.append(nbf.v4.new_code_cell("""# Render publication-grade 4-panel analytical figure
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
fig = plt.figure(figsize=(14, 10), dpi=300)
gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.32, wspace=0.28)

models = ['Traditional Bank\\n(Collateral)', 'Balance Sheet\\n(Uncollateralized)', 'Telemetry Engine\\n(Operational HCS)']

# Panel A: Approval vs Default Rate Trade-Off
ax_a = fig.add_subplot(gs[0, 0])
x = np.arange(len(models))
width = 0.35
app_vals = [14.8, 62.4, 73.6]
def_vals = [3.2, 16.8, 4.8]

rects1 = ax_a.bar(x - width/2, app_vals, width, label='Credit Approval Rate (%)', color='#3182CE', alpha=0.9)
rects2 = ax_a.bar(x + width/2, def_vals, width, label='24-Month Default Rate (%)', color='#E53E3E', alpha=0.9)
ax_a.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax_a.set_title('(A) Credit Access vs. Portfolio Default Dynamics', fontsize=12, fontweight='bold', pad=10)
ax_a.set_xticks(x)
ax_a.set_xticklabels(models, fontsize=9.5)
ax_a.legend(loc='upper left', frameon=True)
ax_a.set_ylim(0, 85)

for r in rects1:
    h = r.get_height()
    ax_a.text(r.get_x() + r.get_width()/2., h + 1.2, f'{h:.1f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')
for r in rects2:
    h = r.get_height()
    ax_a.text(r.get_x() + r.get_width()/2., h + 1.2, f'{h:.1f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')

# Panel B: Cumulative Distribution of Health Credit Score (HCS)
ax_b = fig.add_subplot(gs[0, 1])
scores_t1 = runs_df[runs_df['tier'] == 'Tier 1: Retail Chemist']['hcs_score']
scores_t2 = runs_df[runs_df['tier'] == 'Tier 2: Primary Clinic / Community Pharmacy']['hcs_score']
scores_t3 = runs_df[runs_df['tier'] == 'Tier 3: Secondary Inpatient Hospital']['hcs_score']

ax_b.hist(scores_t1, bins=20, density=True, histtype='step', cumulative=True, label='Tier 1: Retail Chemists', color='#D69E2E', lw=2.2)
ax_b.hist(scores_t2, bins=20, density=True, histtype='step', cumulative=True, label='Tier 2: Primary Clinics', color='#319795', lw=2.2)
ax_b.hist(scores_t3, bins=20, density=True, histtype='step', cumulative=True, label='Tier 3: Hospitals', color='#805AD5', lw=2.2)
ax_b.axvline(35.0, color='#E53E3E', linestyle='--', lw=1.8, label='Approval Threshold (HCS=35)')
ax_b.set_xlabel('Health Credit Score (HCS, 0 - 100)', fontsize=11, fontweight='bold')
ax_b.set_ylabel('Cumulative Probability', fontsize=11, fontweight='bold')
ax_b.set_title('(B) Empirical HCS Distribution Across Facility Tiers', fontsize=12, fontweight='bold', pad=10)
ax_b.legend(loc='lower right', frameon=True, fontsize=9)

# Panel C: Dynamic Revenue-Contingent Repayment
ax_c = fig.add_subplot(gs[1, 0])
days = np.arange(1, 91)
baseline_rev = 500.0 + 80.0 * np.sin(2 * np.pi * days / 30.0) + np.random.normal(0, 35, 90)
baseline_rev[30:60] *= 0.45
fixed_payment = np.full(90, 75.0)
contingent_payment = 0.10 * baseline_rev

ax_c.plot(days, baseline_rev, color='#A0AEC0', lw=1.5, alpha=0.7, label='Daily POS Cash Revenue ($)')
ax_c.plot(days, fixed_payment, color='#E53E3E', lw=2.2, linestyle='--', label='Fixed Commercial Installment ($75/d)')
ax_c.plot(days, contingent_payment, color='#2B6CB0', lw=2.4, label='Revenue-Contingent Deduction (10%)')
ax_c.axvspan(30, 60, color='#FED7D7', alpha=0.5, label='Acute Cashflow Shock Window')
ax_c.set_xlabel('Operating Days (90-Day Window)', fontsize=11, fontweight='bold')
ax_c.set_ylabel('Daily Amount ($ USD)', fontsize=11, fontweight='bold')
ax_c.set_title('(C) Cashflow Preservation: Dynamic vs. Rigid Debt Recovery', fontsize=12, fontweight='bold', pad=10)
ax_c.legend(loc='upper right', frameon=True, fontsize=8.5)

# Panel D: Adversarial Fraud Penalty Function
ax_d = fig.add_subplot(gs[1, 1])
reported_pos = np.linspace(1000, 10000, 50)
wholesale_val = 4500
discrepancy = np.maximum(0, reported_pos - wholesale_val)
penalty = 1.0 / (1.0 + np.exp(-0.002 * (discrepancy - 1200))) * 60.0
effective_hcs = np.maximum(0, 75.0 - penalty)

ax_d.plot(reported_pos, effective_hcs, color='#C53030', lw=2.5, label='Effective HCS After 3-Way Check')
ax_d.axvline(wholesale_val, color='#2B6CB0', linestyle=':', lw=2, label='Wholesale Invoiced Threshold ($4,500)')
ax_d.axhline(35.0, color='#E53E3E', linestyle='--', lw=1.5, label='Credit Approval Cutoff')
ax_d.fill_between(reported_pos, 0, effective_hcs, where=(effective_hcs < 35.0), color='#FED7D7', alpha=0.5, label='Credit Freeze Zone')
ax_d.set_xlabel('Claimed Weekly POS Sales ($ USD)', fontsize=11, fontweight='bold')
ax_d.set_ylabel('Effective Health Credit Score', fontsize=11, fontweight='bold')
ax_d.set_title('(D) Adversarial Multi-Stream Fraud Penalty Function', fontsize=12, fontweight='bold', pad=10)
ax_d.legend(loc='upper right', frameon=True, fontsize=8.5)

plt.show()"""))

    # Discussion & Policy Implications
    cells.append(nbf.v4.new_markdown_cell("""## 4. Key Empirical Insights & Policy Boundaries

1. **Resolving the Credit-Rationing Dilemma**:
   Traditional commercial banks limit default (3.2%) only by rejecting 85.2% of viable healthcare facilities (approving 14.8%). Uncollateralized balance-sheet scoring expands access (62.4%) but generates unsustainable default rates (16.8%) due to cashflow fragility and information opacity. The operational telemetry engine reconciles access and solvency: approving 73.6% of providers while sustaining a low 4.8% default rate.

2. **Cashflow Preservation via Dynamic Debt Recovery**:
   Rigid monthly loan installments precipitate technical defaults during macro shocks (e.g., currency devaluations or temporary doctor absences). Dynamic revenue-contingent deductions ($\rho \cdot R_i(t)$) absorb operational volatility by adjusting repayment amounts to real-time cashflow generation.

3. **Incentive Compatibility & Fraud Resistance**:
   Three-way adversarial reconciliation links retail point-of-sale claims directly to wholesale distributor invoices and banking clearing rails. Inflating transactions imposes immediate inventory purchase and financial transaction costs that exceed the marginal credit limit expansion, deterring fraudulent manipulation.

4. **Ethical & Regulatory Safeguards**:
   - **Clinical Non-Interference**: Software platforms must never restrict electronic health record access or diagnostic tools to enforce debt collection [@ndpa2023act].
   - **Data Portability**: Clinical providers maintain ownership of their telemetry profiles, preventing predatory platform lock-in."""))

    nb['cells'] = cells
    with open(NOTEBOOK_PATH, 'w', encoding='utf-8') as f:
        nbf.write(nb, f)
    print(f"Generated research notebook: {NOTEBOOK_PATH}")

if __name__ == '__main__':
    build_notebook()
