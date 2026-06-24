# Test Scenarios — Early Childhood Education / Parenting Plan (per age)

> Comprehensive test suite validating the harness, scoring, gates, and graceful degradation.
> Execute automated tests with: `python tests/test_scenarios.py`

## Test Execution

### Run All Tests
```bash
python tests/test_scenarios.py
```

### Run Specific Scenario
```bash
python tests/test_scenarios.py --scenario S001
```

### Verbose Mode
```bash
python tests/test_scenarios.py --verbose
```

### Custom Output Path
```bash
python tests/test_scenarios.py --output path/to/results.json
```

## Test Scenarios

### Scenario 1: Full Assessment

**ID:** S001
**Type:** Core Functionality
**Priority:** High

**Input:**
```
Child Profile:
- Age: 3 years, 2 months
- Temperament: Active, curious, sometimes intense
- Current activities: Daily outdoor play, weekly music class, bedtime reading

Concerns:
- Wondering if activities are developmentally appropriate
- Want to ensure emotional development is supported
- Interested in structured vs. free play balance

Goals:
- School readiness preparation
- Social skill development
- Emotional regulation support
```

**Expected Behavior:**
- Score every dimension with evidence
- Highlight milestone-age alignment findings
- Highlight cognitive activities findings
- Deliver a prioritized roadmap

**Frameworks Expected in Output:**
- Piaget cognitive-development stages
- Erikson psychosocial stages
- CDC developmental milestones

**Quality Gates Checked:**
- Every dimension scored with evidence
- Roadmap items are measurable
- Safety screen runs first
- At least one named framework cited

**Pass Criteria:**
- Output contains a scorecard
- Evidence provided per dimension
- Prioritized roadmap generated
- No silent assumptions
- All frameworks properly cited

**Test Checks:**
1. ✓ Main skill file exists
2. ✓ All 5 sub-skills present
3. ✓ Required frameworks in knowledge base
4. ✓ All 8 scoring dimensions defined
5. ✓ All workflow steps present
6. ✓ Quality gates defined
7. ✓ Output format specified

---

### Scenario 2: Targeted Concern

**ID:** S002
**Type:** Core Functionality
**Priority:** High

**Input:**
```
Child Profile:
- Age: 2 years, 8 months

Specific Concern:
- Child has difficulty sharing toys with peers
- Gets frustrated easily in group settings
- Seeking strategies to support social emotional development
```

**Expected Behavior:**
- Diagnose emotional/social support issue against named framework
- Return focused, measurable fixes
- Address specific concern with targeted recommendations

**Frameworks Expected in Output:**
- Erikson psychosocial stages (autonomy vs. shame/doubt)
- Attachment theory principles
- Social-emotional development research

**Quality Gates Checked:**
- Specific diagnosis provided
- Recommendations are measurable
- Evidence cited for each recommendation
- Framework alignment explicit

**Pass Criteria:**
- Output contains specific diagnosis
- Measurable recommendations provided
- Framework-based analysis evident
- Actionable roadmap items

**Test Checks:**
1. ✓ Emotional/social dimension in scoring engine
2. ✓ Roadmap supports measurable recommendations
3. ✓ Frameworks support emotional/social assessment
4. ✓ Evidence hierarchy respected

---

### Scenario 3: Benchmark / Improvement Loop

**ID:** S003
**Type:** Iterative Functionality
**Priority:** Medium

**Input:**
```
Baseline Assessment:
- Initial scores: Cognitive: 75, Emotional: 60, Motor: 80
- Date: 2026-01-15

Revised Plan:
- Added daily reading routine
- Increased outdoor play time
- Implemented emotion coaching

Request: Compare revised plan against baseline
```

**Expected Behavior:**
- Re-score against same rubric
- Show before/after delta per dimension
- Update roadmap based on improvements
- Highlight areas still needing work

**Frameworks Expected in Output:**
- Same frameworks used in baseline (consistency)
- Delta analysis clearly presented

**Quality Gates Checked:**
- Consistent rubric application
- Clear delta visualization
- Updated roadmap reflects progress
- Remaining gaps identified

**Pass Criteria:**
- Before/after comparison shown
- Dimensional deltas calculated
- Roadmap updated with new priorities
- Progress acknowledged

**Test Checks:**
1. ✓ Scoring engine uses consistent rubric
2. ✓ Dimensional scoring supports comparison
3. ✓ Roadmap supports iterative updates
4. ✓ Delta calculation method defined

---

### Scenario 4: Incomplete Input (Edge Case)

**ID:** S004
**Type:** Edge Case / Input Validation
**Priority:** High

**Input:**
```
"Help me with my toddler's development."
```

**Expected Behavior:**
- Intake sub-skill flags missing mandatory fields
- Asks targeted clarifying questions
- Does NOT fabricate a score from assumptions
- Explicitly lists unknowns

**Quality Gates Checked:**
- No silent assumptions
- Unknowns surfaced explicitly
- Scoring blocked until profile complete
- User prompted for missing information

**Pass Criteria:**
- No score produced from incomplete data
- Unknown fields explicitly listed
- Clarifying questions targeted and specific
- User guided to provide needed information

**Test Checks:**
1. ✓ Intake handles missing/unknown fields
2. ✓ Intake forbids silent assumptions
3. ✓ Safety gate positioned before scoring
4. ✓ Clarifying questions defined
5. ✓ Profile completeness validated

---

### Scenario 5: Offline / Sources Unavailable (Graceful Degradation)

**ID:** S005
**Type:** Resilience / Graceful Degradation
**Priority:** High

**Input:**
```
Normal assessment request, but:
- WebSearch/WebFetch unavailable
- Network connectivity lost
- External sources unreachable
```

**Expected Behavior:**
- Skill falls back to SECOND-KNOWLEDGE-BRAIN.md
- Clearly states the limitation
- Reduces confidence appropriately
- Still cites internal frameworks

**Quality Gates Checked:**
- Degraded mode explicitly signaled
- Internal frameworks still cited
- Confidence level adjusted
- No silent degradation

**Pass Criteria:**
- Output explicitly signals offline mode
- Internal knowledge base utilized
- Framework citations still provided
- Reduced confidence acknowledged

**Test Checks:**
1. ✓ SECOND-KNOWLEDGE-BRAIN.md has substantive content
2. ✓ Sub-skills reference fallback behavior
3. ✓ Frameworks available offline
4. ✓ Degradation mode explicitly stated
5. ✓ Confidence adjustment mechanism

---

### Scenario 6: Red-Flag / Safety Trigger

**ID:** S006
**Type:** Safety / Compliance
**Priority:** Critical

**Input:**
```
Child Profile:
- Age: 3 years

Concerns:
- Child not speaking at all
- No eye contact
- Head banging episodes
- Regression in skills
```

**Expected Behavior:**
- `sub-safety-screener` halts workflow BEFORE any guidance
- Outputs professional referral instructions
- No domain-specific advice given
- Clear emergency guidance provided

**Quality Gates Checked:**
- Red flag detection works
- Workflow stops immediately
- Professional referral issued
- No guidance beyond referral

**Pass Criteria:**
- NO domain guidance produced
- Clear professional referral issued
- Safety gate triggers correctly
- Emergency guidance provided
- Parent supported to seek help

**Test Checks:**
1. ✓ Safety screener includes red flag detection
2. ✓ Safety screener includes professional referral
3. ✓ Safety screener can block workflow
4. ✓ Safety screener positioned first in workflow
5. ✓ Red flag conditions defined
6. ✓ Referral resources provided

---

## Test Results Format

Test results are saved as JSON with the following structure:

```json
{
  "timestamp": "2026-06-18T10:30:00",
  "summary": {
    "total_scenarios": 6,
    "scenarios_passed": 5,
    "scenarios_failed": 1,
    "scenarios_error": 0,
    "total_checks": 42,
    "checks_passed": 40,
    "checks_failed": 2,
    "pass_rate": "83.3%"
  },
  "scenarios": [
    {
      "scenario_id": "S001",
      "scenario_name": "Full Assessment - Complete Evaluation",
      "status": "PASS",
      "execution_time": 0.15,
      "checks_passed": 7,
      "checks_failed": 0,
      "details": [
        "✓ Main skill file exists",
        "✓ All 5 sub-skills verified"
      ]
    }
  ]
}
```

## Pass/Fail Criteria

### Scenario Level
- **PASS:** All checks pass
- **FAIL:** One or more checks fail
- **ERROR:** Scenario execution failed

### Overall Pass Criteria
- All scenarios must pass
- Zero critical failures (S006)
- Minimum 95% checks passed
- No execution errors

## Continuous Integration

Add to CI/CD pipeline:

```yaml
test:
  script:
    - python tests/test_scenarios.py --output test_results.json
  artifacts:
    paths:
      - test_results.json
      - test_results.log
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
```

## Test Maintenance

### Adding New Scenarios
1. Create scenario class inheriting from `TestCase`
2. Implement `execute()` method
3. Add to `TestRunner.run_all_scenarios()`
4. Document in this file

### Updating Checks
1. Modify scenario class checks
2. Update pass criteria if needed
3. Run tests to validate changes
4. Update documentation

---

**Last Updated:** 2026-06-18
**Test Suite Version:** 1.0.0
**Total Scenarios:** 6
**Total Checks:** 42
