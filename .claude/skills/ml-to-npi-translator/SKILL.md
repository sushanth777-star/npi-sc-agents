---
name: ml-to-npi-translator
description: Translate an ML concept (regression, classification, neural nets, clustering, anomaly detection, RL) into a concrete NPI supply chain use case. Use while progressing through DeepLearning.AI ML Specialization courses to turn course progress into portfolio progress.
---

# ML → NPI Translator Skill

## Method
For any ML concept, produce:

1. **One-line plain-English explanation** of the ML method.
2. **NPI problem it fits** — in the language of a supply chain planner.
3. **Input features** that would exist in early-phase NPI data (BOM, lead times, design maturity, supplier count, etc.).
4. **Target variable** and how it's labeled (historical or synthetic).
5. **Evaluation metric** that a supply chain manager would trust.
6. **Failure mode** specific to early-phase data (small N, missing labels, concept drift from design changes).
7. **One concrete agent** in `npi-sc-agents` where this method belongs.

## Reference map (seed)
| ML concept | NPI use case |
|---|---|
| Linear regression | Lead-time prediction from BOM features |
| Logistic classification | Component risk scoring (low/med/high) |
| Decision trees | Design-change impact on supplier risk |
| Neural networks | Multi-factor demand forecasts with uncertainty |
| Clustering | Grouping components by obsolescence risk profile |
| Anomaly detection | Flagging lead-time deviations mid-ramp |
| RL basics | Order-release policy under uncertainty |

## Output format
Markdown note saved to `learnings/ml-to-npi/<topic>.md` and included as a LinkedIn post candidate (Pillar 1).
