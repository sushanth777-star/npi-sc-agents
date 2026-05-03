---
name: weekly-ship-checklist
description: Enforce Sushanth's weekly ship definition for the NPI platform. Use at the end of Saturday or Sunday build blocks to verify a unit of work is actually "shipped" — not just coded. Mirrors the Build > Ship > Share loop.
---

# Weekly Ship Checklist

A unit of work is only "shipped" when ALL of these are true. Incomplete ships do not count toward the Plans vs. Shipped scorecard.

## Definition of Shipped

### Code
- [ ] Pushed to `main` on github.com/sushanth777-star/npi-sc-agents
- [ ] Tests pass in CI
- [ ] At least one unit test covers the change
- [ ] Code has docstrings on public functions

### Docs
- [ ] README updated if user-facing
- [ ] CHANGELOG entry added
- [ ] Agent docs updated if the change affects an agent

### Public artifact
- [ ] GitHub release tagged if a milestone
- [ ] Worked example notebook exists and runs
- [ ] No broken links in repo

### Share
- [ ] LinkedIn post drafted (not necessarily published yet — respect Tue-Thu timing)
- [ ] Notion project tracker moved to "Shipped"

### Learn
- [ ] 1 line logged in `learnings.md` — what surprised me, what I'd do differently

## If any checkbox is unchecked
Do NOT mark as shipped in the scorecard. Either finish the missing item this session, or explicitly move it to next week and name the blocker.

## Fri-Sat-Sun rhythm
- Friday: BUILD. Goal is "compiles + pushes to branch."
- Saturday: BUILD + SHIP. Goal is the full list above through "Share draft."
- Sunday: SHARE. Publish the LinkedIn post, plan next week.
