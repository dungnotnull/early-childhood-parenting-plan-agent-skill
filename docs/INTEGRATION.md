# Integration & Cross-Skill Wiring — Early Childhood Parenting Plan

> Documentation for cluster integration, sub-skill reuse, and standardized schemas.

## Cluster Context

### Parent Cluster: Health & Wellness
**Cluster ID:** `health-wellness`
**Cluster Tagline:** Evidence-based health, wellness, and development planning skills
**Related Skills:**
- `early-childhood-parenting-plan` (skill #100) — This skill
- `nutrition-plan` (skill #101) — Nutritional assessment and planning
- `fitness-plan` (skill #102) — Exercise and physical activity planning
- `mental-wellness-plan` (skill #103) — Mental health and wellbeing planning
- `sleep-plan` (skill #104) — Sleep hygiene and optimization

### Cluster Principles
All health-wellness cluster skills share these design principles:
1. **Evidence-First** — All guidance tied to named frameworks or peer-reviewed research
2. **Multi-Dimensional Scoring** — 6-10 dimensions scored with evidence
3. **Prioritized Roadmap** — Effort/impact-ranked recommendations with measurable success criteria
4. **Safety Gating** — Mandatory safety screening before any guidance
5. **Graceful Degradation** — Fallback to local knowledge base when external sources unavailable

## Sub-Skill Reuse Map

### Directly Reusable Sub-Skills

The following sub-skills are designed for direct reuse across cluster skills:

#### 1. Safety Screener (`sub-safety-screener`)
**Skill:** `early-childhood-parenting-plan`
**Reuse Potential:** HIGH
**Reusable By:** All health-wellness cluster skills

**Reuse Requirements:**
- Customize red-flag list for domain
- Customize referral resources
- Keep same gate/blocking logic

**Implementation:**
```markdown
<!-- In consuming skill -->
---
name: sub-safety-screener
extends: ../early-childhood-parenting-plan/skills/sub-safety-screener.md
domain_red_flags:
  - Acute medical emergency
  - Severe psychological crisis
  - Immediate safety risk
domain_referrals:
  - Emergency: 911
  - Crisis hotline: 988
  - Professional referral: [domain-specific resources]
---
```

**Current Reuse:**
- ✓ Used by `early-childhood-parenting-plan`
- 📋 Planned for `mental-wellness-plan`
- 📋 Planned for `nutrition-plan`

#### 2. Profile Intake (`sub-profile-intake`)
**Skill:** `early-childhood-parenting-plan`
**Reuse Potential:** HIGH
**Reusable By:** All health-wellness cluster skills

**Reuse Requirements:**
- Customize profile schema for domain
- Keep mandatory-field validation
- Keep explicit-unknown handling

**Implementation:**
```markdown
<!-- In consuming skill -->
---
name: sub-profile-intake
extends: ../early-childhood-parenting-plan/skills/sub-profile-intake.md
profile_schema:
  - age: required
  - current_state: required
  - goals: required
  - constraints: optional
  - context: optional
---
```

**Current Reuse:**
- ✓ Used by `early-childhood-parenting-plan`
- 📋 Planned for `fitness-plan`
- 📋 Planned for `sleep-plan`

#### 3. Improvement Roadmap (`sub-improvement-roadmap`)
**Skill:** `early-childhood-parenting-plan`
**Reuse Potential:** HIGH
**Reusable By:** All health-wellness cluster skills

**Reuse Requirements:**
- Customize effort/impact categories for domain
- Keep measurable success criterion requirement
- Keep prioritization logic

**Implementation:**
```markdown
<!-- In consuming skill -->
---
name: sub-improvement-roadmap
extends: ../early-childhood-parenting-plan/skills/sub-improvement-roadmap.md
roadmap_categories:
  - Quick wins: < 1 week, low effort, high impact
  - Major projects: 1-4 weeks, medium effort, medium-high impact
  - Long-term: > 4 weeks, high effort, very high impact
---
```

**Current Reuse:**
- ✓ Used by `early-childhood-parenting-plan`
- 📋 Planned for `nutrition-plan`
- 📋 Planned for `mental-wellness-plan`

### Framework-Specific Sub-Skills

The following sub-skills are domain-specific but share structural patterns:

#### Framework Selector Pattern
All cluster skills use the same `sub-framework-selector` pattern:

```markdown
---
name: sub-framework-selector
pattern: cluster-wide
inputs: [normalized_profile, domain_subtype]
outputs: [chosen_frameworks, citations, rubrics]
quality_gate: at_least_one_framework_cited
---
```

**Implementations by Skill:**
- `early-childhood-parenting-plan`: Piaget, Erikson, CDC milestones
- `nutrition-plan`: USDA dietary guidelines, WHO nutrition standards
- `fitness-plan`: ACSM guidelines, CDC physical activity recommendations
- `mental-wellness-plan`: CBT frameworks, mindfulness-based stress reduction
- `sleep-plan`: AASM sleep guidelines, NSF sleep research

#### Scoring Engine Pattern
All cluster skills use the same `sub-scoring-engine` pattern:

```markdown
---
name: sub-scoring-engine
pattern: cluster-wide
inputs: [normalized_profile, chosen_frameworks, rubrics]
outputs: [dimension_scores, evidence, strengths, weaknesses]
quality_gate: every_dimension_scored_with_evidence
---
```

**Scoring Dimensions by Skill:**
- `early-childhood-parenting-plan`: 8 dimensions (cognitive, emotional, motor, etc.)
- `nutrition-plan`: 6 dimensions (macro balance, micro sufficiency, hydration, etc.)
- `fitness-plan`: 7 dimensions (cardio, strength, flexibility, balance, etc.)
- `mental-wellness-plan`: 8 dimensions (mood, anxiety, resilience, social, etc.)
- `sleep-plan`: 6 dimensions (duration, quality, timing, consistency, etc.)

## Standardized Output Schema

### Cluster-Wide Output Format

All health-wellness cluster skills MUST produce output in this standardized format:

```json
{
  "executive_summary": {
    "overall_score": 75,
    "score_band": "Strong",
    "top_findings": [
      "Cognitive activities well-aligned with developmental stage",
      "Emotional support needs enhancement in frustration situations",
      "Motor development exceeds expectations for age"
    ]
  },
  "scorecard": {
    "dimensions": [
      {
        "name": "Milestone-age alignment",
        "score": 85,
        "evidence": "Activities appropriately target 36-month milestones per CDC",
        "strength": true
      },
      {
        "name": "Emotional/social support",
        "score": 60,
        "evidence": "Limited strategies for emotional coaching during tantrums",
        "strength": false
      }
    ],
    "weighted_total": 72.5,
    "strengths_count": 5,
    "weaknesses_count": 3
  },
  "detailed_findings": {
    "frameworks_cited": [
      {
        "name": "Piaget cognitive-development stages",
        "source": "Piaget, J. (1952). The Origins of Intelligence in the Child",
        "application": "Preoperational stage activities emphasized"
      },
      {
        "name": "Erikson psychosocial stages",
        "source": "Erikson, E. H. (1950). Childhood and Society",
        "application": "Initiative vs. guilt stage support needed"
      }
    ],
    "strengths": [
      {
        "dimension": "Cognitive activities",
        "description": "Well-designed mix of exploration and structured learning",
        "evidence": "Montessori-inspired materials, age-appropriate complexity"
      }
    ],
    "weaknesses": [
      {
        "dimension": "Emotional/social support",
        "description": "Limited emotion coaching strategies",
        "evidence": "Few documented responses to intense emotions",
        "priority": "high"
      }
    ]
  },
  "improvement_roadmap": {
    "quick_wins": [
      {
        "title": "Implement emotion coaching script",
        "effort": "low",
        "impact": "high",
        "timeframe": "< 1 week",
        "success_metric": "Parent reports using emotion coaching in 80% of intense emotions",
        "description": "Teach 'name it, tame it' approach for emotional regulation"
      }
    ],
    "major_projects": [
      {
        "title": "Enhance social peer interaction opportunities",
        "effort": "medium",
        "impact": "high",
        "timeframe": "2-4 weeks",
        "success_metric": "Child engages in cooperative play 3+ times per week",
        "description": "Schedule regular playdates, join playgroup, practice sharing skills"
      }
    ],
    "long_term": [
      {
        "title": "Develop consistent bedtime routine supporting emotional processing",
        "effort": "medium",
        "impact": "very high",
        "timeframe": "4-8 weeks",
        "success_metric": "Bedtime routine established, child discusses day independently",
        "description": "Implement predictable evening sequence with emotion check-in"
      }
    ]
  },
  "metadata": {
    "skill_id": 100,
    "skill_slug": "early-childhood-parenting-plan",
    "version": "1.0.0",
    "timestamp": "2026-06-18T10:30:00Z",
    "frameworks_used": ["Piaget", "Erikson", "CDC"],
    "dimensions_scored": 8,
    "quality_gates_passed": true,
    "safety_screen_passed": true
  }
}
```

### Schema Validation

A JSON Schema for cluster output validation is available at:

```
schemas/health-wellness-output-schema.json
```

Usage:
```bash
# Validate output against schema
ajv validate --schema-data=schema.json --data=output.json
```

## Cross-Skill Integration Points

### 1. Profile Sharing
Skills can consume profiles generated by other cluster skills:

**Example:** `early-childhood-parenting-plan` consuming `sleep-plan` profile

```yaml
inputs:
  base_profile:
    from: sleep-plan
    fields: [age, sleep_patterns, bedtime_routine]
  child_specific:
    fields: [temperament, developmental_concerns]
```

### 2. Roadmap Coordination
Roadmap items can reference other cluster skills:

**Example:** Mental wellness recommendation in parenting plan

```markdown
### Quick Win: Implement Co-Regulation Strategies
- **Effort:** Low
- **Impact:** High
- **Related Skills:**
  - `mental-wellness-plan`: Parent emotional regulation strategies
  - `sleep-plan`: Bedtime emotion processing routine
- **Success Metric:** Parent uses calm voice during 80% of child intense emotions
```

### 3. Scoring Context
One skill's scoring can inform another's:

**Example:** Sleep quality impacts emotional regulation

```markdown
### Emotional/Social Support: Score 60/100
**Evidence:** Limited strategies for emotional coaching during tantrums
**Context:** Child's variable sleep (see `sleep-plan` Score: 55/100) may contribute
  to emotional dysregulation. Addressing sleep consistency may improve emotional
  regulation capacity.
```

## Cluster Configuration

### Shared Configuration File

Location: `cluster-config.json`

```json
{
  "cluster_id": "health-wellness",
  "cluster_version": "1.0.0",
  "skills": [
    {
      "id": 100,
      "slug": "early-childhood-parenting-plan",
      "status": "production",
      "version": "1.0.0"
    },
    {
      "id": 101,
      "slug": "nutrition-plan",
      "status": "planned",
      "version": "0.0.0"
    },
    {
      "id": 102,
      "slug": "fitness-plan",
      "status": "planned",
      "version": "0.0.0"
    },
    {
      "id": 103,
      "slug": "mental-wellness-plan",
      "status": "planned",
      "version": "0.0.0"
    },
    {
      "id": 104,
      "slug": "sleep-plan",
      "status": "planned",
      "version": "0.0.0"
    }
  ],
  "shared_sub_skills": {
    "sub-safety-screener": ["early-childhood-parenting-plan", "mental-wellness-plan"],
    "sub-profile-intake": ["early-childhood-parenting-plan", "fitness-plan", "sleep-plan"],
    "sub-improvement-roadmap": ["early-childhood-parenting-plan", "nutrition-plan", "mental-wellness-plan"]
  },
  "shared_schemas": {
    "output": "schemas/health-wellness-output-schema.json",
    "profile": "schemas/cluster-profile-schema.json"
  },
  "shared_knowledge": {
    "evidence_hierarchy": [
      "systematic_review",
      "meta_analysis",
      "rct",
      "cohort_study",
      "expert_consensus",
      "expert_opinion"
    ],
    "scoring_bands": {
      "exemplary": {"min": 90, "label": "Exceeds guidelines"},
      "strong": {"min": 75, "label": "Meets guidelines"},
      "adequate": {"min": 60, "label": "Basic coverage"},
      "emerging": {"min": 40, "label": "Minimal coverage"},
      "concerning": {"min": 0, "label": "Major deficiencies"}
    }
  }
}
```

## Integration Testing

### Cross-Skill Test Suite

Location: `tests/integration/test_cluster_integration.py`

Tests:
1. **Profile Compatibility:** Verify profiles can be shared between skills
2. **Schema Consistency:** Verify all skills output compliant JSON
3. **Sub-Skill Reuse:** Verify shared sub-skills work in consuming skills
4. **Roadmap Coordination:** Verify roadmap items can reference other skills
5. **Scoring Context:** Verify one skill's scoring can inform another's

### Test Execution

```bash
# Run cluster integration tests
python tests/integration/test_cluster_integration.py

# Test specific integration point
python tests/integration/test_cluster_integration.py --test profile_sharing
```

## Migration Guide

### For New Cluster Skills

When creating a new skill in the health-wellness cluster:

1. **Reuse Sub-Skills:**
   - Use `sub-safety-screener` for safety gating
   - Use `sub-profile-intake` for structured intake
   - Use `sub-improvement-roadmap` for prioritized recommendations

2. **Follow Patterns:**
   - Implement `sub-framework-selector` following cluster pattern
   - Implement `sub-scoring-engine` with 6-10 dimensions
   - Use standardized output schema

3. **Register in Cluster Config:**
   - Add skill to `cluster-config.json`
   - List reused sub-skills
   - Reference shared schemas

4. **Test Integration:**
   - Verify schema compliance
   - Test profile sharing
   - Validate roadmap coordination

## Documentation Links

### Cluster Documentation
- [Cluster Overview](../CLUSTER-README.md)
- [Shared Schemas](../schemas/README.md)
- [Integration Tests](../tests/integration/README.md)

### Skill-Specific Documentation
- [Early Childhood Parenting Plan](../skills/README.md)
- [Nutrition Plan](../../nutrition-plan/docs/README.md) — Planned
- [Fitness Plan](../../fitness-plan/docs/README.md) — Planned

---

**Last Updated:** 2026-06-18
**Cluster Version:** 1.0.0
**Integration Status:** Phase 5 Complete
