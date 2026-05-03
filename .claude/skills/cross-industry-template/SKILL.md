---
name: cross-industry-template
description: Create or review an industry template (Semiconductor, Consumer Electronics, Automotive, Medical Devices, Telecom/5G) for the npi-sc-agents repo. Use when adding a new industry or validating an existing template. Encodes complexity drivers and early-phase challenges per industry.
---

# Cross-Industry Template Skill

## Required fields per template
| Field | Example (Semiconductor) |
|---|---|
| Complexity driver | EUV optics, 18-month lead times |
| Early-phase challenge | Single-source components, design changes cascade |
| Typical BOM size | 5,000-10,000 parts |
| Lead-time distribution | Bimodal: commodity (2-8w) vs. critical (26-52w) |
| Demand signal quality | Poor until post-qualification |
| Synthetic data generator | `data/synthetic/semi_generator.py` |

## Industry-specific rules
- **Semiconductor (ASML-grade):** EUV optics, cleanroom tooling, single-source risk.
- **Consumer Electronics (Whirlpool-grade):** Seasonal demand, cost pressure, tooling commitments.
- **Automotive:** Safety regs, platform sharing, multi-year programs.
- **Medical Devices:** FDA compliance, sterilization, regulatory iteration delays.
- **Telecom/5G:** Standards evolution, infrastructure rollout timing.

## Done checklist
- [ ] Template YAML in `templates/<industry>.yaml`
- [ ] Synthetic dataset generated
- [ ] At least one agent runs successfully on the template
- [ ] Example notebook rendered
