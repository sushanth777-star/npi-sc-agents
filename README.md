# NPI Supply Chain Intelligence Platform

Multi-agent AI system for New Product Introduction supply chain decision-making.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)] [![License MIT](https://img.shields.io/badge/License-MIT-green)] [![Phase 0](https://img.shields.io/badge/Phase-0-Foundation-orange)]

Predicts component lead times, assesses supplier risk, and optimizes NPI phase-in decisions using domain-trained AI agents.

## Why This Exists

New Product Introduction is not steady-state planning. Component lead times are long, demand is unclear, and the right order quantities are decisions made on instinct and spreadsheet memory. That creates reactive behavior, hidden risks, and tribal knowledge that is hard to scale or benchmark across programs.

This platform exists to capture that practitioner experience in repeatable AI workflows, starting with the toughest early NPI problem: lead-time prediction.

## Current Capabilities

The project currently delivers a Phase 0 lead-time predictor agent.

- Uses Python and `scikit-learn` to predict component lead time in weeks.
- Trains a `RandomForestRegressor` on synthetic NPI BOM data generated to represent category, supplier maturity, cost, volume, and historical lead time.
- Accepts component inputs such as category, supplier confidence, design maturity, annual volume, and unit cost.

### Quick Demo

```bash
python -m src.cli demo
```

```text
=== Model Accuracy (test set) ===
  R²  : 0.61
  MAE : 4.3 weeks

=== Sample Predictions ===
Category       Conf  Maturity    Vol  Cost (€)   Pred (wk)  Description
semiconductor  0.30     0.50    500     850.00        22.8  Long-lead, single-source chip
optical        0.50     0.60    200     320.00        12.4  Custom lens, moderate maturity
mechanical     0.75     0.90   1000      45.00         8.1  Mature machined bracket
```

### Predict a single component

```bash
python -m src.cli predict --category semiconductor --confidence 0.3 --maturity 0.5 --volume 500 --cost 850
```

## Platform Architecture

```
Data Layer
  synthetic BOM data -> future real procurement data
      │
      ▼
Agent Layer
  Lead-Time Predictor -> future agents in planned phases
      │
      ▼
Interface Layer
  CLI today -> future FastAPI + React dashboard
```

## Development Roadmap

| Phase | Timeline | Agent / Focus | Status |
|---|---|---|---|
| Phase 0 | Mar-May 2026 | Lead-Time Predictor + CLI | ✅ Active |
| Phase 1 | Jun-Aug 2026 | Component Risk Assessment | Planned |
| Phase 2 | Sep-Dec 2026 | Phase-In/Out + Long Lead Time Ordering | Planned |
| Phase 3 | Jan-Jun 2027 | Multi-agent orchestration + React dashboard | Planned |
| Phase 4 | Jul-Dec 2027 | Industry templates + white paper | Planned |
| Phase 5 | Jan-Jul 2028 | Full platform with 6 agents | Planned |

## Getting Started

1. Clone the repository:

```bash
git clone https://github.com/sushanth777-star/npi-sc-agents.git
cd npi-sc-agents
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the demo:

```bash
python -m src.cli demo
```

> Python 3.10+ is required.

## Project Structure

```
npi-sc-agents/
├── src/
│   ├── agents/
│   │   └── lead_time_predictor.py
│   ├── data/
│   │   └── synthetic_bom.py
│   ├── cli.py
│   └── __init__.py
├── tests/
├── docs/
├── README.md
└── requirements.txt
```

## About This Project

Built by an NPI supply chain professional with 10+ years of experience across semiconductor equipment and consumer electronics manufacturing.

This is a practitioner-built platform designed by someone who has lived the NPI planning problems this project solves. It is intended to bridge real-world NPI decision-making with AI automation.

Open to collaboration from supply chain practitioners and ML engineers.

License: MIT
