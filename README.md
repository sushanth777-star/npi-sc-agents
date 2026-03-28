# NPI Supply Chain Intelligence Agents

AI-powered agents for New Product Introduction (NPI) supply chain decision-making.

## What This Solves

NPI supply chains face a unique challenge: **when to commit capital to long-lead, high-risk components against uncertain revenue ramp.** No existing tool — Kinaxis, Blue Yonder, o9 Solutions, SAP IBP — addresses this specifically. They optimize steady-state planning. This system optimizes the chaotic transition.

## Current Status: Phase 0 — Foundation

Building the first agent: **NPI Lead-Time Predictor** using regression models on synthetic BOM data.

## Project Structure

```
npi-sc-agents/
├── src/
│   ├── agents/          # Agent implementations
│   ├── data/            # Synthetic data generators
│   └── utils/           # Shared utilities
├── tests/               # Unit tests
├── docs/                # Documentation
├── examples/            # Usage examples
└── requirements.txt     # Python dependencies
```

## Quick Start

```bash
# Clone the repo
git clone https://github.com/sushanth777-star/npi-sc-agents.git
cd npi-sc-agents

# Install dependencies
pip install -r requirements.txt

# Run the lead-time predictor
python -m src.agents.lead_time_predictor
```

## Agents Roadmap

| # | Agent | Status | Phase |
|---|-------|--------|-------|
| 1 | Lead-Time Predictor | In Progress | 0 |
| 2 | Component Risk Assessment | Planned | 1 |
| 3 | Phase-In/Phase-Out Strategy | Planned | 2 |
| 4 | Long Lead Time Ordering Calendar | Planned | 2 |

## Built By

**Sushanth Purandhar** — Technical Project Lead, NPI Supply Chain @ ASML
- 10+ years NPI experience across semiconductor equipment & consumer electronics
- Building at the intersection of NPI domain expertise and AI

## License

MIT
