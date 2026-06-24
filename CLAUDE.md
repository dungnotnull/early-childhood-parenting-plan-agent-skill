# CLAUDE.md — Early Childhood Education / Parenting Plan (per age)

**Skill name:** `early-childhood-parenting-plan`
**Tagline:** Build and score an age-appropriate early-childhood development & parenting plan.
**Source idea:** #100 (cluster: `health-wellness`)
**Current phase:** Phase 4 — Testing & Validation (initial build complete)

## Problem This Skill Solves
Parents face conflicting advice and need an age-appropriate plan aligned to cognitive, emotional, and motor milestones — without pseudoscience or pressure.

## Harness Flow Summary
1. **sub-safety-screener** → Detect situations that require professional referral or that make automated guidance unsafe, and gate the workflow accordingly.
2. **sub-profile-intake** → Collect a complete, normalized profile before any analysis so downstream scoring is grounded in real inputs, not assumptions.
3. **sub-framework-selector** → Map the intake context to one or more named, citable evaluation frameworks so scoring is never ad hoc.
4. **sub-scoring-engine** → Produce a transparent, dimension-by-dimension score (0-100 or band) with evidence for every sub-score.
5. **sub-improvement-roadmap** → Convert weaknesses into a sequenced, effort/impact-ranked action plan the user can execute.
6. **main (synthesis)** → assemble the scored deliverable + prioritized roadmap and run final quality gates.

## Gates
**Safety gate:** `sub-safety-screener` MUST run before any guidance is produced. On any red flag, STOP and refer the user to a qualified professional.

## Sub-skills
- `skills/sub-safety-screener.md` — Screen inputs for red-flag / emergency conditions before any guidance is produced.
- `skills/sub-profile-intake.md` — Structured intake of child age, temperament, and family context plus goals, constraints, and context.
- `skills/sub-framework-selector.md` — Select the most appropriate world-renowned child-development framework(s) for this case.
- `skills/sub-scoring-engine.md` — Multi-dimensional scoring of the parenting plan against the selected framework.
- `skills/sub-improvement-roadmap.md` — Prioritized improvement roadmap for the development with effort/impact.

## Tools Required
WebSearch, WebFetch, Read, Write, Bash

## Knowledge Sources
- [CDC Learn the Signs / Act Early](https://www.cdc.gov/ncbddd/actearly/)
- [American Academy of Pediatrics](https://www.aap.org)
- [Harvard Center on the Developing Child](https://developingchild.harvard.edu)
- [Zero to Three](https://www.zerotothree.org)

ArXiv / research categories crawled: q-bio.NC

## Supporting Tools
- `tools/knowledge_updater.py` — crawl4ai pipeline that refreshes `SECOND-KNOWLEDGE-BRAIN.md` weekly from the sources above.

## Active Development Tasks
- [x] Scaffold deliverables and sub-skills
- [x] Define scoring dimensions against named frameworks
- [ ] Expand `SECOND-KNOWLEDGE-BRAIN.md` with first crawl batch
- [ ] Add 3 more adversarial test scenarios
- [ ] Wire shared cluster sub-skills for reuse

## Reference Docs
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — living domain knowledge base
