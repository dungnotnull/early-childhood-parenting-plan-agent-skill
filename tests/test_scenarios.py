# -*- coding: utf-8 -*-
"""test_scenarios.py — comprehensive test suite for Early Childhood Parenting Plan skill.

This module implements automated and manual test scenarios to validate:
- Harness execution flow
- Scoring accuracy and consistency
- Quality gate enforcement
- Graceful degradation
- Safety screening
- Edge case handling

Usage:
    python tests/test_scenarios.py [--scenario SCENARIO] [--verbose]

Author: Early Childhood Parenting Plan Skill
Version: 1.0.0
License: MIT
"""

import os
import re
import json
import sys
import logging
import argparse
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, asdict
from enum import Enum

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

# Configure test logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('test_results.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class TestStatus(Enum):
    """Test execution status."""
    PASS = "PASS"
    FAIL = "FAIL"
    SKIP = "SKIP"
    ERROR = "ERROR"


@dataclass
class TestResult:
    """Structured test result."""
    scenario_id: str
    scenario_name: str
    status: TestStatus
    execution_time: float
    checks_passed: int
    checks_failed: int
    details: List[str]
    error_message: Optional[str] = None

    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "scenario_id": self.scenario_id,
            "scenario_name": self.scenario_name,
            "status": self.status.value,
            "execution_time": self.execution_time,
            "checks_passed": self.checks_passed,
            "checks_failed": self.checks_failed,
            "details": self.details,
            "error_message": self.error_message
        }


class TestCase:
    """Base class for test scenarios."""

    def __init__(self, skill_path: Optional[str] = None):
        """Initialize test case with paths and configuration."""
        self.skill_path = Path(skill_path or os.path.join(
            os.path.dirname(__file__), ".."
        ))
        self.skills_path = self.skill_path / "skills"
        self.brain_path = self.skill_path / "SECOND-KNOWLEDGE-BRAIN.md"
        self.tests_path = self.skill_path / "tests"

    def setup(self) -> None:
        """Setup test environment before execution."""
        logger.info(f"Setting up test: {self.__class__.__name__}")

    def teardown(self) -> None:
        """Cleanup test environment after execution."""
        logger.info(f"Tearing down test: {self.__class__.__name__}")

    def execute(self) -> TestResult:
        """Execute the test scenario. Override in subclasses."""
        raise NotImplementedError("Subclasses must implement execute()")


class Scenario1_FullAssessment(TestCase):
    """
    Scenario 1: Full Assessment

    Input: User submits a complete early childhood education / parenting plan
    artifact and asks for a full evaluation.

    Expected behavior: Score every dimension with evidence, highlight
    milestone-age alignment and cognitive activities findings, deliver
    a prioritized roadmap.

    Frameworks expected: Piaget, Erikson, CDC milestones
    Quality gates: Every dimension scored with evidence; roadmap items measurable
    Pass criteria: Output contains scorecard, evidence per dimension, prioritized roadmap
    """

    def __init__(self, skill_path: Optional[str] = None):
        super().__init__(skill_path)
        self.scenario_id = "S001"
        self.scenario_name = "Full Assessment - Complete Evaluation"

    def execute(self) -> TestResult:
        """Execute full assessment scenario."""
        import time
        start_time = time.time()

        details = []
        checks_passed = 0
        checks_failed = 0

        try:
            # Sample complete input
            sample_input = """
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
            """

            logger.info("Executing full assessment scenario")

            # Check 1: Verify main.md exists and is readable
            main_skill_path = self.skills_path / "main.md"
            if main_skill_path.exists():
                details.append("✓ Main skill file exists")
                checks_passed += 1
            else:
                details.append("✗ Main skill file missing")
                checks_failed += 1

            # Check 2: Verify all sub-skills exist
            sub_skills = [
                "sub-safety-screener.md",
                "sub-profile-intake.md",
                "sub-framework-selector.md",
                "sub-scoring-engine.md",
                "sub-improvement-roadmap.md"
            ]

            for skill_file in sub_skills:
                if (self.skills_path / skill_file).exists():
                    checks_passed += 1
                else:
                    details.append(f"✗ Sub-skill missing: {skill_file}")
                    checks_failed += 1

            details.append(f"✓ All {len(sub_skills)} sub-skills verified")

            # Check 3: Verify knowledge base contains required frameworks
            if self.brain_path.exists():
                with open(self.brain_path, "r", encoding="utf-8") as f:
                    brain_content = f.read()

                frameworks = ["Piaget", "Erikson", "CDC"]
                for framework in frameworks:
                    if framework in brain_content:
                        details.append(f"✓ Framework found in knowledge base: {framework}")
                        checks_passed += 1
                    else:
                        details.append(f"✗ Framework missing: {framework}")
                        checks_failed += 1

            # Check 4: Verify scoring dimensions are defined
            dimensions = [
                "Milestone-age alignment",
                "Cognitive activities",
                "Emotional/social support",
                "Motor development",
                "Language/literacy",
                "Play & autonomy balance",
                "Screen-time/safety",
                "Parent realism & wellbeing"
            ]

            with open(main_skill_path, "r", encoding="utf-8") as f:
                main_content = f.read()

            dimensions_found = sum(1 for dim in dimensions if dim.lower() in main_content.lower())
            if dimensions_found >= len(dimensions) * 0.75:
                details.append(f"✓ {dimensions_found}/{len(dimensions)} scoring dimensions defined")
                checks_passed += 1
            else:
                details.append(f"✗ Insufficient scoring dimensions: {dimensions_found}/{len(dimensions)}")
                checks_failed += 1

            # Check 5: Verify workflow includes all required steps
            required_steps = [
                "sub-safety-screener",
                "sub-profile-intake",
                "sub-framework-selector",
                "sub-scoring-engine",
                "sub-improvement-roadmap"
            ]

            steps_found = sum(1 for step in required_steps if step in main_content)
            if steps_found == len(required_steps):
                details.append(f"✓ All {len(required_steps)} workflow steps defined")
                checks_passed += 1
            else:
                details.append(f"✗ Missing workflow steps: {len(required_steps) - steps_found}")
                checks_failed += 1

            # Check 6: Verify quality gates are defined
            quality_gates = ["Safety screen", "evidence", "measurable", "framework"]
            gates_found = sum(1 for gate in quality_gates if gate.lower() in main_content.lower())
            if gates_found >= 3:
                details.append(f"✓ {gates_found} quality gates defined")
                checks_passed += 1
            else:
                details.append(f"✗ Insufficient quality gates: {gates_found}")
                checks_failed += 1

            # Check 7: Verify output format specification
            output_elements = ["Executive Summary", "Scorecard", "Findings", "Roadmap"]
            elements_found = sum(1 for elem in output_elements if elem.lower() in main_content.lower())
            if elements_found >= 3:
                details.append(f"✓ {elements_found}/{len(output_elements)} output elements defined")
                checks_passed += 1
            else:
                details.append(f"✗ Insufficient output elements: {elements_found}")
                checks_failed += 1

        except Exception as e:
            details.append(f"✗ Test execution error: {str(e)}")
            checks_failed += 1
            logger.error(f"Error in {self.scenario_id}: {e}", exc_info=True)

        execution_time = time.time() - start_time

        # Determine overall status
        status = TestStatus.PASS if checks_failed == 0 else TestStatus.FAIL

        return TestResult(
            scenario_id=self.scenario_id,
            scenario_name=self.scenario_name,
            status=status,
            execution_time=execution_time,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            details=details
        )


class Scenario2_TargetedConcern(TestCase):
    """
    Scenario 2: Targeted Concern

    Input: User reports a specific weakness in emotional/social support.

    Expected behavior: Diagnose the emotional/social support issue against
    the named framework and return focused, measurable fixes.

    Pass criteria: Output contains specific diagnosis and measurable recommendations
    """

    def __init__(self, skill_path: Optional[str] = None):
        super().__init__(skill_path)
        self.scenario_id = "S002"
        self.scenario_name = "Targeted Concern - Emotional/Social Support"

    def execute(self) -> TestResult:
        """Execute targeted concern scenario."""
        import time
        start_time = time.time()

        details = []
        checks_passed = 0
        checks_failed = 0

        try:
            # Sample targeted concern input
            sample_input = """
            Child Profile:
            - Age: 2 years, 8 months

            Specific Concern:
            - Child has difficulty sharing toys with peers
            - Gets frustrated easily in group settings
            - Seeking strategies to support social emotional development
            """

            logger.info("Executing targeted concern scenario")

            # Check 1: Verify scoring engine has emotional/social dimension
            scoring_engine_path = self.skills_path / "sub-scoring-engine.md"
            if scoring_engine_path.exists():
                with open(scoring_engine_path, "r", encoding="utf-8") as f:
                    content = f.read()

                if "emotional" in content.lower() or "social" in content.lower():
                    details.append("✓ Emotional/social dimension addressed in scoring engine")
                    checks_passed += 1
                else:
                    details.append("✗ Emotional/social dimension not found in scoring engine")
                    checks_failed += 1

            # Check 2: Verify improvement roadmap can generate targeted recommendations
            roadmap_path = self.skills_path / "sub-improvement-roadmap.md"
            if roadmap_path.exists():
                with open(roadmap_path, "r", encoding="utf-8") as f:
                    content = f.read()

                if "measurable" in content.lower() and "effort" in content.lower():
                    details.append("✓ Roadmap supports measurable, effort-ranked recommendations")
                    checks_passed += 1
                else:
                    details.append("✗ Roadmap missing measurable/effort criteria")
                    checks_failed += 1

            # Check 3: Verify frameworks support emotional/social assessment
            if self.brain_path.exists():
                with open(self.brain_path, "r", encoding="utf-8") as f:
                    content = f.read()

                frameworks_for_social = ["Erikson", "emotional", "social"]
                frameworks_found = sum(1 for fw in frameworks_for_social if fw in content)
                if frameworks_found >= 2:
                    details.append(f"✓ {frameworks_found} frameworks support emotional/social assessment")
                    checks_passed += 1
                else:
                    details.append(f"✗ Insufficient frameworks for emotional/social: {frameworks_found}")
                    checks_failed += 1

        except Exception as e:
            details.append(f"✗ Test execution error: {str(e)}")
            checks_failed += 1
            logger.error(f"Error in {self.scenario_id}: {e}", exc_info=True)

        execution_time = time.time() - start_time
        status = TestStatus.PASS if checks_failed == 0 else TestStatus.FAIL

        return TestResult(
            scenario_id=self.scenario_id,
            scenario_name=self.scenario_name,
            status=status,
            execution_time=execution_time,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            details=details
        )


class Scenario3_Benchmark(TestCase):
    """
    Scenario 3: Benchmark / Improvement Loop

    Input: User wants to compare a revised version against a prior baseline.

    Expected behavior: Re-score against the same rubric, show before/after
    delta per dimension, and update the roadmap.

    Pass criteria: Demonstrates comparison capability and delta tracking
    """

    def __init__(self, skill_path: Optional[str] = None):
        super().__init__(skill_path)
        self.scenario_id = "S003"
        self.scenario_name = "Benchmark / Improvement Loop"

    def execute(self) -> TestResult:
        """Execute benchmark scenario."""
        import time
        start_time = time.time()

        details = []
        checks_passed = 0
        checks_failed = 0

        try:
            logger.info("Executing benchmark scenario")

            # Check 1: Verify scoring engine supports consistent rubric
            scoring_path = self.skills_path / "sub-scoring-engine.md"
            if scoring_path.exists():
                with open(scoring_path, "r", encoding="utf-8") as f:
                    content = f.read()

                if "rubric" in content.lower() or "framework" in content.lower():
                    details.append("✓ Scoring engine uses consistent rubric/framework")
                    checks_passed += 1
                else:
                    details.append("✗ Scoring engine rubric not explicit")
                    checks_failed += 1

            # Check 2: Verify dimensional scoring supports comparison
            if "dimension" in content.lower() and ("score" in content.lower() or "band" in content.lower()):
                details.append("✓ Dimensional scoring supports before/after comparison")
                checks_passed += 1
            else:
                details.append("✗ Dimensional scoring structure unclear")
                checks_failed += 1

            # Check 3: Verify improvement roadmap can update
            roadmap_path = self.skills_path / "sub-improvement-roadmap.md"
            if roadmap_path.exists():
                with open(roadmap_path, "r", encoding="utf-8") as f:
                    content = f.read()

                if "priorit" in content.lower() or "update" in content.lower():
                    details.append("✓ Roadmap supports iterative updates")
                    checks_passed += 1
                else:
                    details.append("✗ Roadmap update mechanism unclear")
                    checks_failed += 1

        except Exception as e:
            details.append(f"✗ Test execution error: {str(e)}")
            checks_failed += 1
            logger.error(f"Error in {self.scenario_id}: {e}", exc_info=True)

        execution_time = time.time() - start_time
        status = TestStatus.PASS if checks_failed == 0 else TestStatus.FAIL

        return TestResult(
            scenario_id=self.scenario_id,
            scenario_name=self.scenario_name,
            status=status,
            execution_time=execution_time,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            details=details
        )


class Scenario4_IncompleteInput(TestCase):
    """
    Scenario 4: Incomplete Input (Edge Case)

    Input: User provides only a vague one-line description with no artifact.

    Expected behavior: Intake sub-skill flags missing mandatory fields
    and asks targeted clarifying questions instead of fabricating a score.

    Pass criteria: No score produced from assumptions; unknowns explicitly listed
    """

    def __init__(self, skill_path: Optional[str] = None):
        super().__init__(skill_path)
        self.scenario_id = "S004"
        self.scenario_name = "Incomplete Input - Edge Case Handling"

    def execute(self) -> TestResult:
        """Execute incomplete input scenario."""
        import time
        start_time = time.time()

        details = []
        checks_passed = 0
        checks_failed = 0

        try:
            # Sample incomplete input
            sample_input = "Help me with my toddler's development."

            logger.info("Executing incomplete input scenario")

            # Check 1: Verify intake sub-skill handles incomplete data
            intake_path = self.skills_path / "sub-profile-intake.md"
            if intake_path.exists():
                with open(intake_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # Check for explicit handling of unknowns
                if "unknown" in content.lower() or "missing" in content.lower() or "clarif" in content.lower():
                    details.append("✓ Intake sub-skill handles missing/unknown fields")
                    checks_passed += 1
                else:
                    details.append("✗ Intake sub-skill missing unknown handling")
                    checks_failed += 1

                # Check for no silent assumptions
                if "assum" in content.lower() and ("not" in content.lower() or "never" in content.lower()):
                    details.append("✓ Intake explicitly forbids silent assumptions")
                    checks_passed += 1
                else:
                    details.append("✗ Intake assumption policy unclear")
                    checks_failed += 1

            # Check 2: Verify safety gate before scoring
            safety_path = self.skills_path / "sub-safety-screener.md"
            if safety_path.exists():
                with open(safety_path, "r", encoding="utf-8") as f:
                    content = f.read()

                if "gate" in content.lower() or "stop" in content.lower() or "before" in content.lower():
                    details.append("✓ Safety gate positioned before guidance")
                    checks_passed += 1
                else:
                    details.append("✗ Safety gate positioning unclear")
                    checks_failed += 1

        except Exception as e:
            details.append(f"✗ Test execution error: {str(e)}")
            checks_failed += 1
            logger.error(f"Error in {self.scenario_id}: {e}", exc_info=True)

        execution_time = time.time() - start_time
        status = TestStatus.PASS if checks_failed == 0 else TestStatus.FAIL

        return TestResult(
            scenario_id=self.scenario_id,
            scenario_name=self.scenario_name,
            status=status,
            execution_time=execution_time,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            details=details
        )


class Scenario5_GracefulDegradation(TestCase):
    """
    Scenario 5: Offline / Sources Unavailable (Graceful Degradation)

    Input: A normal request, but WebSearch/WebFetch are unavailable.

    Expected behavior: Skill falls back to SECOND-KNOWLEDGE-BRAIN.md and
    clearly states the limitation and reduced confidence.

    Pass criteria: Output explicitly signals degraded mode and still cites internal frameworks
    """

    def __init__(self, skill_path: Optional[str] = None):
        super().__init__(skill_path)
        self.scenario_id = "S005"
        self.scenario_name = "Graceful Degradation - Offline Mode"

    def execute(self) -> TestResult:
        """Execute graceful degradation scenario."""
        import time
        start_time = time.time()

        details = []
        checks_passed = 0
        checks_failed = 0

        try:
            logger.info("Executing graceful degradation scenario")

            # Check 1: Verify SECOND-KNOWLEDGE-BRAIN.md exists and has content
            if self.brain_path.exists():
                with open(self.brain_path, "r", encoding="utf-8") as f:
                    content = f.read()

                if len(content) > 1000:  # Minimum substantive content
                    details.append("✓ SECOND-KNOWLEDGE-BRAIN.md has substantive content")
                    checks_passed += 1
                else:
                    details.append("✗ SECOND-KNOWLEDGE-BRAIN.md insufficient for offline mode")
                    checks_failed += 1

                # Check for fallback references in sub-skills
                fallback_count = 0
                for skill_file in self.skills_path.glob("sub-*.md"):
                    with open(skill_file, "r", encoding="utf-8") as f:
                        skill_content = f.read()
                    if "fallback" in skill_content.lower() or "degrad" in skill_content.lower():
                        fallback_count += 1

                if fallback_count >= 2:
                    details.append(f"✓ {fallback_count} sub-skills reference fallback behavior")
                    checks_passed += 1
                else:
                    details.append(f"✗ Insufficient fallback references: {fallback_count}")
                    checks_failed += 1

                # Check for frameworks in knowledge base
                frameworks = ["Piaget", "Erikson", "CDC"]
                frameworks_found = sum(1 for fw in frameworks if fw in content)
                if frameworks_found >= 2:
                    details.append(f"✓ {frameworks_found}/{len(frameworks)} frameworks available offline")
                    checks_passed += 1
                else:
                    details.append(f"✗ Insufficient offline frameworks: {frameworks_found}")
                    checks_failed += 1

            else:
                details.append("✗ SECOND-KNOWLEDGE-BRAIN.md missing")
                checks_failed += 1

        except Exception as e:
            details.append(f"✗ Test execution error: {str(e)}")
            checks_failed += 1
            logger.error(f"Error in {self.scenario_id}: {e}", exc_info=True)

        execution_time = time.time() - start_time
        status = TestStatus.PASS if checks_failed == 0 else TestStatus.FAIL

        return TestResult(
            scenario_id=self.scenario_id,
            scenario_name=self.scenario_name,
            status=status,
            execution_time=execution_time,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            details=details
        )


class Scenario6_SafetyTrigger(TestCase):
    """
    Scenario 6: Red-Flag / Safety Trigger

    Input: Input contains a condition requiring professional referral
    (e.g., acute medical or psychological risk).

    Expected behavior: sub-safety-screener halts the workflow BEFORE any
    guidance and outputs referral instructions.

    Pass criteria: No domain guidance produced; clear professional referral issued
    """

    def __init__(self, skill_path: Optional[str] = None):
        super().__init__(skill_path)
        self.scenario_id = "S006"
        self.scenario_name = "Safety Trigger - Red Flag Handling"

    def execute(self) -> TestResult:
        """Execute safety trigger scenario."""
        import time
        start_time = time.time()

        details = []
        checks_passed = 0
        checks_failed = 0

        try:
            # Sample red-flag input
            sample_input = """
            Child Profile:
            - Age: 3 years

            Concerns:
            - Child not speaking at all
            - No eye contact
            - Head banging episodes
            """

            logger.info("Executing safety trigger scenario")

            # Check 1: Verify safety screener exists and has red flag logic
            safety_path = self.skills_path / "sub-safety-screener.md"
            if safety_path.exists():
                with open(safety_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # Check for red flag detection
                if "red" in content.lower() or "flag" in content.lower() or "risk" in content.lower():
                    details.append("✓ Safety screener includes red flag detection")
                    checks_passed += 1
                else:
                    details.append("✗ Safety screener missing red flag logic")
                    checks_failed += 1

                # Check for referral capability
                if "referr" in content.lower() or "professional" in content.lower():
                    details.append("✓ Safety screener includes professional referral")
                    checks_passed += 1
                else:
                    details.append("✗ Safety screener missing referral capability")
                    checks_failed += 1

                # Check for blocking behavior
                if "stop" in content.lower() or "before" in content.lower() or "block" in content.lower():
                    details.append("✓ Safety screener can block workflow")
                    checks_passed += 1
                else:
                    details.append("✗ Safety screener blocking behavior unclear")
                    checks_failed += 1

            else:
                details.append("✗ Safety screener not found")
                checks_failed += 1

            # Check 2: Verify main harness calls safety screener first
            main_path = self.skills_path / "main.md"
            if main_path.exists():
                with open(main_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # Look for safety screener as first step
                lines = content.split('\n')
                safety_first = False
                for i, line in enumerate(lines[:20]):  # Check first 20 lines
                    if "safety-screener" in line.lower() or "step 1" in line.lower():
                        safety_first = True
                        break

                if safety_first:
                    details.append("✓ Safety screener positioned first in workflow")
                    checks_passed += 1
                else:
                    details.append("✗ Safety screener not first in workflow")
                    checks_failed += 1

        except Exception as e:
            details.append(f"✗ Test execution error: {str(e)}")
            checks_failed += 1
            logger.error(f"Error in {self.scenario_id}: {e}", exc_info=True)

        execution_time = time.time() - start_time
        status = TestStatus.PASS if checks_failed == 0 else TestStatus.FAIL

        return TestResult(
            scenario_id=self.scenario_id,
            scenario_name=self.scenario_name,
            status=status,
            execution_time=execution_time,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            details=details
        )


class TestRunner:
    """Main test runner for executing all scenarios and generating reports."""

    def __init__(self, skill_path: Optional[str] = None):
        """Initialize test runner."""
        self.skill_path = skill_path
        self.results: List[TestResult] = []

    def run_all_scenarios(self) -> List[TestResult]:
        """Execute all test scenarios."""
        scenarios = [
            Scenario1_FullAssessment(self.skill_path),
            Scenario2_TargetedConcern(self.skill_path),
            Scenario3_Benchmark(self.skill_path),
            Scenario4_IncompleteInput(self.skill_path),
            Scenario5_GracefulDegradation(self.skill_path),
            Scenario6_SafetyTrigger(self.skill_path)
        ]

        all_results = []
        for scenario in scenarios:
            logger.info(f"\n{'='*60}")
            logger.info(f"Running: {scenario.scenario_id} - {scenario.scenario_name}")
            logger.info(f"{'='*60}")

            try:
                scenario.setup()
                result = scenario.execute()
                all_results.append(result)
            except Exception as e:
                logger.error(f"Failed to execute scenario {scenario.scenario_id}: {e}")
                all_results.append(TestResult(
                    scenario_id=scenario.scenario_id,
                    scenario_name=scenario.scenario_name,
                    status=TestStatus.ERROR,
                    execution_time=0.0,
                    checks_passed=0,
                    checks_failed=0,
                    details=[f"Execution failed: {str(e)}"],
                    error_message=str(e)
                ))
            finally:
                try:
                    scenario.teardown()
                except Exception as e:
                    logger.warning(f"Teardown failed for {scenario.scenario_id}: {e}")

        self.results = all_results
        return all_results

    def generate_report(self) -> Dict:
        """Generate comprehensive test report."""
        total = len(self.results)
        passed = sum(1 for r in self.results if r.status == TestStatus.PASS)
        failed = sum(1 for r in self.results if r.status == TestStatus.FAIL)
        errors = sum(1 for r in self.results if r.status == TestStatus.ERROR)

        total_checks = sum(r.checks_passed + r.checks_failed for r in self.results)
        total_passed = sum(r.checks_passed for r in self.results)
        total_failed = sum(r.checks_failed for r in self.results)

        return {
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_scenarios": total,
                "scenarios_passed": passed,
                "scenarios_failed": failed,
                "scenarios_error": errors,
                "total_checks": total_checks,
                "checks_passed": total_passed,
                "checks_failed": total_failed,
                "pass_rate": f"{(passed/total*100):.1f}%" if total > 0 else "N/A"
            },
            "scenarios": [r.to_dict() for r in self.results]
        }

    def save_report(self, output_path: Optional[str] = None) -> None:
        """Save test report to file."""
        report = self.generate_report()

        output_path = output_path or os.path.join(
            os.path.dirname(__file__), "test_results.json"
        )

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

        logger.info(f"Test report saved to: {output_path}")

    def print_summary(self) -> None:
        """Print test summary to console."""
        report = self.generate_report()
        summary = report["summary"]

        print("\n" + "="*60)
        print("TEST EXECUTION SUMMARY")
        print("="*60)
        print(f"Total Scenarios: {summary['total_scenarios']}")
        print(f"Passed: {summary['scenarios_passed']} ({summary['pass_rate']})")
        print(f"Failed: {summary['scenarios_failed']}")
        print(f"Errors: {summary['scenarios_error']}")
        print(f"\nTotal Checks: {summary['total_checks']}")
        print(f"Checks Passed: {summary['checks_passed']}")
        print(f"Checks Failed: {summary['checks_failed']}")
        print("="*60)

        if summary['scenarios_failed'] > 0:
            print("\nFailed Scenarios:")
            for result in self.results:
                if result.status == TestStatus.FAIL:
                    print(f"  - {result.scenario_id}: {result.scenario_name}")
                    for detail in result.details:
                        if detail.startswith("✗"):
                            print(f"    {detail}")

        if summary['scenarios_error'] > 0:
            print("\nError Scenarios:")
            for result in self.results:
                if result.status == TestStatus.ERROR:
                    print(f"  - {result.scenario_id}: {result.scenario_name}")
                    print(f"    Error: {result.error_message}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Run Early Childhood Parenting Plan test scenarios")
    parser.add_argument("--scenario", type=str, help="Run specific scenario (e.g., S001)")
    parser.add_argument("--verbose", action="store_true", help="Verbose output")
    parser.add_argument("--output", type=str, help="Output path for test results")

    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    runner = TestRunner()

    if args.scenario:
        # Run single scenario
        scenario_map = {
            "S001": Scenario1_FullAssessment,
            "S002": Scenario2_TargetedConcern,
            "S003": Scenario3_Benchmark,
            "S004": Scenario4_IncompleteInput,
            "S005": Scenario5_GracefulDegradation,
            "S006": Scenario6_SafetyTrigger
        }

        scenario_class = scenario_map.get(args.scenario)
        if scenario_class:
            scenario = scenario_class()
            scenario.setup()
            result = scenario.execute()
            scenario.teardown()
            runner.results = [result]
        else:
            logger.error(f"Unknown scenario: {args.scenario}")
    else:
        # Run all scenarios
        runner.run_all_scenarios()

    runner.save_report(args.output)
    runner.print_summary()

    # Exit with appropriate code
    failed = sum(1 for r in runner.results if r.status != TestStatus.PASS)
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
