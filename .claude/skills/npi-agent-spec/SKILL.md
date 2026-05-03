---
name: npi-agent-spec
description: Write a specification for a new agent in the npi-sc-agents repo. Use when starting a new agent (e.g. Component Risk, Phase-in/Phase-out, Long Lead Time Ordering, High Design Risk, Financial Obsolescence, Demand Scenario) or reviewing an existing one. Enforces the early-phase NPI framing, synthetic-data requirement, and CLI + docs format.
---

# NPI Agent Specification Skill

## Scope of agents in this system
All agents target **early-phase NPI** (design-to-pilot), where uncertainty is highest and standard supply chain tools fail. Not ramp-to-service tools.

## Required sections for every agent spec

### 1. Problem statement (1 paragraph)
What decision does this agent support? Frame in the user's language (NPI manager, SC planner).

### 2. Early-phase NPI framing
Why is this problem hard specifically BEFORE specifications are frozen? What breaks when design is only 70% locked?

### 3. Inputs
- Data schema (columns, types, units)
- Source: must be synthetic or public (no proprietary data ever)
- Minimum viable dataset size

### 4. Outputs
- Structured output (JSON schema)
- Human-readable summary
- Confidence / uncertainty quantification

### 5. Method
- Core algorithm (regression, classification, heuristic, LLM-backed reasoning)
- Why this method fits early-phase uncertainty
- Known failure modes

### 6. Cross-industry applicability
How does this agent adapt for: Semiconductor, Consumer Electronics, Automotive, Medical Devices, Telecom/5G? At least 2 concrete examples.

### 7. CLI interface
```
python -m npi_sc_agents.<agent_name> --input <file> --config <yaml> --output <dir>
```

### 8. Docs deliverables
- README section in repo root
- Agent-specific docs at `docs/agents/<agent_name>.md`
- 1 worked example notebook

### 9. Success metric
Working demo + passes tests + one LinkedIn post demonstrating the agent on synthetic data.

## Data rules
- **No ASML proprietary data. Ever.** If uncertain, it's proprietary.
- Prefer: public BOMs, arXiv datasets, synthetic data generators, government supply chain statistics.
- Document the synthetic generator in `data/synthetic/<agent>_generator.py`.

## Done checklist
- [ ] Spec written and committed
- [ ] Synthetic dataset generator exists
- [ ] CLI runs end-to-end
- [ ] Tests pass
- [ ] README updated
- [ ] Worked example notebook rendered
- [ ] LinkedIn post drafted (see `npi-linkedin-post` skill)
