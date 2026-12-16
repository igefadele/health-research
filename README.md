# Clinical Telemetry, Health Informatics & Healthcare Operations Suite

This repository houses the public replication packages, empirical datasets, and simulation code for submission-ready papers in the **MEDQRIB** research series.

> **Project Scope:** Health Informatics, Distributed Telemetry & Healthcare Operations  
> **Lead Researcher:** Ige Fadele (MedQrib Research / Independent)  
> **ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  

---

## Submission-Ready Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Status | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|:---:|
| **`paper7-emergency-referral-search-friction`** | *Emergency Referral Search Friction — Information Asymmetry and Emergency Search Friction in Urban Healthcare: A Spatial Routing Model for Acute Referrals* | Submission-Ready | [`./papers/paper7-emergency-referral-search-friction`](./papers/paper7-emergency-referral-search-friction) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper8-event-driven-hospital-telemetry`** | *Event-Driven Hospital Telemetry — Event-Driven Hospital Capacity Telemetry: Eliminating Manual State Updates in Clinical Availability Engines* | Submission-Ready | [`./papers/paper8-event-driven-hospital-telemetry`](./papers/paper8-event-driven-hospital-telemetry) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper9-pharmacy-batch-fefo-simulation`** | *Pharmacy Batch FEFO Simulation — Mitigating Expiry Decay and Working Capital Loss in African Community Pharmacies: An Empirical First-Expired-First-Out (FEFO) Simulation* | Submission-Ready | [`./papers/paper9-pharmacy-batch-fefo-simulation`](./papers/paper9-pharmacy-batch-fefo-simulation) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper10-telemetry-credit-underwriting`** | *Telemetry Credit Underwriting — Lending Against Operational Telemetry: Algorithmic Working Capital Underwriting for Private Outpatient Clinics in Frontier Markets* | Submission-Ready | [`./papers/paper10-telemetry-credit-underwriting`](./papers/paper10-telemetry-credit-underwriting) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper11-micro-health-insurance-informal-labor`** | *Micro-Health Insurance Informal Labor — Micro-Health Insurance for Informal Labor: Actuarial Calibration and Dynamic Reserve Sizing for Daily Mobile Premium Collections* | Submission-Ready | [`./papers/paper11-micro-health-insurance-informal-labor`](./papers/paper11-micro-health-insurance-informal-labor) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper14-health-data-sovereignty-ndpa-gdpr`** | *Health Data Sovereignty (NDPA / GDPR / HIPAA) — Cross-Facility Telemetry and Patient Privacy in Federated Health Platforms: Evaluating the Nigeria Data Protection Act (NDPA 2023) Against GDPR and HIPAA* | Submission-Ready | [`./papers/paper14-health-data-sovereignty-ndpa-gdpr`](./papers/paper14-health-data-sovereignty-ndpa-gdpr) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper15-controlled-substances-pos-governance`** | *Controlled Substances POS Governance — Point-of-Sale Verification and Controlled Substance Governance in Fragmented Retail Drug Markets: A Regulatory Informatics Architecture* | Submission-Ready | [`./papers/paper15-controlled-substances-pos-governance`](./papers/paper15-controlled-substances-pos-governance) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
medqrib/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper7-emergency-referral-search-friction/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper8-event-driven-hospital-telemetry/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper9-pharmacy-batch-fefo-simulation/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper10-telemetry-credit-underwriting/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper11-micro-health-insurance-informal-labor/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper14-health-data-sovereignty-ndpa-gdpr/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper15-controlled-substances-pos-governance/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```

---

## Zenodo DOI & Archival Releases

Each paper subfolder is archived on Zenodo with a **permanent Zenodo Concept DOI** representing the work across its lifecycle, alongside versioned snapshot DOIs (`<slug>-v<version>`) corresponding to specific peer-reviewed revisions. Reviewers and readers can access the frozen archival snapshots and cite specific versions directly via the Zenodo badges in the table above or the `CITATION.cff` file inside each paper directory.

---

## Replication & Usage Instructions

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/igefadele/medqrib.git
   cd medqrib
   ```
2. **Navigate to the Target Paper Package:**
   ```bash
   cd papers/paper7-emergency-referral-search-friction
   ```
3. **Execute Numerical Models & Reproduce Plots:**
   Inspect the paper-specific `README.md` for exact dependencies, then execute the replication scripts directly.

---

## Citation

```bibtex
@misc{fadele2026_medqrib_suite,
  title={Clinical Telemetry, Health Informatics & Healthcare Operations Suite},
  author={Ige Fadele},
  year={2026},
  howpublished={\url{https://github.com/igefadele/medqrib}}
}
```

---
*Maintained under Open Science principles for rigorous academic verification and algorithmic reproducibility.*
