# PROJECT-detail.md — Early Childhood Education / Parenting Plan (per age)

## Executive Summary
`early-childhood-parenting-plan` turns Claude into a child-development specialist grounded in developmental psychology and evidence-based pedagogy. It runs a research-first harness that intakes the user's case, binds it to named world-renowned frameworks, scores it on 8 dimensions, and returns a prioritized improvement roadmap with effort/impact. The skill is self-improving: `tools/knowledge_updater.py` continuously refreshes its knowledge base from authoritative sources.

## Problem Statement
Parents face conflicting advice and need an age-appropriate plan aligned to cognitive, emotional, and motor milestones — without pseudoscience or pressure.

## Target Users & Use Cases
- Primary: practitioners and non-experts who need an expert-grade, evidence-based assessment of their early childhood education / parenting plan (per age) artifact.
- Trigger examples:
  - User says: "Full assessment" → skill score every dimension with evidence, highlight milestone-age alignment and cognitive activities findings, deliver a prioritized roadmap
  - User says: "Targeted concern" → skill diagnose the emotional/social support issue against the named framework and return focused, measurable fixes
  - User says: "Benchmark / improvement loop" → skill re-score against the same rubric, show the before/after delta per dimension, and update the roadmap

## Harness Architecture
```
intake/requirements
    │  safety-screener → profile-intake → framework-selector → scoring-engine → improvement-roadmap → synthesis
    ▼
[named frameworks] → [multi-dimensional scoring] → [prioritized roadmap] → [quality/compliance gates] → DELIVERABLE
```

## Evaluation Frameworks (world-renowned, citable)
- **Piaget cognitive-development stages** — Cognitive milestone mapping
- **Erikson psychosocial stages** — Emotional development
- **CDC developmental milestones** — Evidence-based milestone checklist
- **Montessori / Reggio Emilia / STEM pedagogies** — Activity design
- **Attachment theory (secure-base parenting)** — Caregiver-child relationship

## Scoring Dimensions
1. Milestone-age alignment
2. Cognitive activities
3. Emotional/social support
4. Motor development
5. Language/literacy
6. Play & autonomy balance
7. Screen-time/safety
8. Parent realism & wellbeing

## Full Sub-Skill Catalog
### `sub-safety-screener`
- **Purpose:** Detect situations that require professional referral or that make automated guidance unsafe, and gate the workflow accordingly.
- **Inputs:** Normalized profile, free-text concerns
- **Outputs:** Risk classification (green/amber/red), required disclaimers, and referral guidance when triggered
- **Tools:** Read, WebSearch
- **Quality gate:** Red-flag list checked; on any red flag the skill STOPS and refers to a qualified professional before any other output.
### `sub-profile-intake`
- **Purpose:** Collect a complete, normalized profile before any analysis so downstream scoring is grounded in real inputs, not assumptions.
- **Inputs:** Free-form user description, uploaded artifacts, answers to clarifying questions
- **Outputs:** Normalized profile object (JSON-like) with goals, constraints, current state, and explicit unknowns flagged
- **Tools:** Read, WebSearch
- **Quality gate:** All mandatory fields captured or explicitly marked 'unknown'; no silent assumptions.
### `sub-framework-selector`
- **Purpose:** Map the intake context to one or more named, citable evaluation frameworks so scoring is never ad hoc.
- **Inputs:** Normalized profile, domain sub-type
- **Outputs:** Chosen framework(s) with citation, rationale, and the scoring rubric they imply
- **Tools:** Read, WebSearch, WebFetch
- **Quality gate:** At least one named framework selected with a source citation and a documented reason.
### `sub-scoring-engine`
- **Purpose:** Produce a transparent, dimension-by-dimension score (0-100 or band) with evidence for every sub-score.
- **Inputs:** Normalized profile, selected framework + rubric
- **Outputs:** Per-dimension scores, weighted total, strengths, and ranked weaknesses each tied to evidence
- **Tools:** Read, WebSearch
- **Quality gate:** Every dimension has a numeric score AND a one-line evidence/justification; no unscored dimension.
### `sub-improvement-roadmap`
- **Purpose:** Convert weaknesses into a sequenced, effort/impact-ranked action plan the user can execute.
- **Inputs:** Scored weaknesses, user constraints
- **Outputs:** Prioritized roadmap (Quick wins / Major projects / Long-term) with effort, impact, and success metric per item
- **Tools:** Read, Write
- **Quality gate:** Every recommendation has effort, impact, and a measurable success criterion.

## Skill File Format Specification
Each skill file uses YAML frontmatter (`name`, `description`) followed by: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates. `skills/main.md` is the harness entry point and invokes the sub-skills above in order.

## E2E Execution Flow
1. Parse the user request and uploaded artifact(s).
2. Run intake/requirements sub-skill; flag unknowns (no silent assumptions).
3. Run sub-safety-screener; STOP and refer out on any red flag.
4. Select governing framework(s) and rubric.
5. Score every dimension with cited evidence.
6. Generate the prioritized roadmap (effort/impact + success metric).
7. Run quality/devil's-advocate review.
8. Synthesize the final professional deliverable; pass all quality gates before display.

## SECOND-KNOWLEDGE-BRAIN Integration
- Sources: CDC Learn the Signs / Act Early, American Academy of Pediatrics, Harvard Center on the Developing Child, Zero to Three
- ArXiv categories: q-bio.NC
- Search queries: "early childhood development milestones", "montessori reggio pedagogy evidence", "attachment parenting"
- Append format: dated entries with Title, Authors, Year, Venue, DOI/Link, Relevance.

## Supporting Tools Spec
`tools/knowledge_updater.py`: crawl4ai → fetch → parse → score (recency × relevance) → dedupe (URL/DOI hash) → append to `SECOND-KNOWLEDGE-BRAIN.md`. Schedule: weekly cron.

## Quality Gates (must all pass before output)
- Every scored dimension has evidence.
- At least one named framework cited.
- Roadmap items each have effort, impact, and a measurable success metric.
- Safety screen passed / referral issued. Devil's-advocate review passed.

## Test Scenarios
1. **Full assessment** — Input: User submits a complete early childhood education / parenting plan artifact and asks for a full evaluation → Expected: Score every dimension with evidence, highlight milestone-age alignment and cognitive activities findings, deliver a prioritized roadmap
2. **Targeted concern** — Input: User reports a specific weakness in emotional/social support → Expected: Diagnose the emotional/social support issue against the named framework and return focused, measurable fixes
3. **Benchmark / improvement loop** — Input: User wants to compare a revised version against a prior baseline → Expected: Re-score against the same rubric, show the before/after delta per dimension, and update the roadmap

## Key Design Decisions
1. Scoring is always bound to named, citable frameworks — never ad hoc.
2. Intake forbids silent assumptions; unknowns are surfaced.
3. Roadmap is effort/impact-ranked and measurable.
4. Knowledge base is self-updating for trend alignment.
5. Safety/compliance gating is mandatory and blocking.
