# Digital Health Systems, Clinical AI, and Health Informatics

This repository houses the public replication packages, empirical datasets, and simulation code for published and submitted papers in this research theme.

> **Theme Scope:** Digital Health Systems, Clinical AI Safety, and Health-System Informatics.

> **Lead Researcher:** Ige Amos Fadele  
> **ORCID:** [https://orcid.org/0009-0008-1730-2124](https://orcid.org/0009-0008-1730-2124)  

---

## Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|
| **`paper1-emergency-referral-search-friction`** | *Information Asymmetry and Emergency Search Friction in Urban Healthcare: A Spatial Routing Model for Acute Referrals* | [`./papers/paper1-emergency-referral-search-friction`](./papers/paper1-emergency-referral-search-friction) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-event-driven-hospital-telemetry`** | *Event-Driven Hospital Capacity Telemetry: Eliminating Manual State Updates in Clinical Availability Engines* | [`./papers/paper2-event-driven-hospital-telemetry`](./papers/paper2-event-driven-hospital-telemetry) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-pharmacy-batch-fefo-simulation`** | *Mitigating Expiry Decay and Working Capital Loss in African Community Pharmacies: An Empirical First-Expired-First-Out (FEFO) Simulation* | [`./papers/paper3-pharmacy-batch-fefo-simulation`](./papers/paper3-pharmacy-batch-fefo-simulation) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
health-research/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper1-emergency-referral-search-friction/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper2-event-driven-hospital-telemetry/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper3-pharmacy-batch-fefo-simulation/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```
