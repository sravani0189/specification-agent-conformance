# Implementation Conformance Annotation Guideline

Version: 1.0 (Pilot Draft)
Project: Specification-Agent Conformance
Dataset: SWE-bench Verified
Agent: SWE-agent + Claude 3.5 Sonnet

## 1. Objective

Evaluate whether an AI-agent-generated implementation satisfies
the behavioral requirements expressed in the original GitHub issue.

Conformance is assessed independently of benchmark resolution.

## 2. Annotation Unit

One original developer issue paired with one submitted agent patch.

## 3. Evidence

Annotators may inspect:
- Original problem statement
- Submitted agent patch
- Relevant repository code at the base commit
- Independently executed behavioral tests

Do not inspect benchmark outcomes or reference solutions
before recording the initial conformance judgment.

## 4. Conformance Labels

CONFORMANT:
Sufficient evidence establishes that the submitted implementation
satisfies all identified primary behavioral requirements.

PARTIALLY_CONFORMANT:
Evidence establishes that some, but not all, of the identified
requirements are satisfied.

NONCONFORMANT:
Evidence establishes that the implementation does not satisfy
the primary requested behavior.

INSUFFICIENT_EVIDENCE:
The available evidence does not support a defensible judgment.

## 5. Additional Dimensions

Requirement coverage:
- FULL
- PARTIAL
- NONE
- UNKNOWN

Unrequested changes:
- YES
- NO
- UNKNOWN

Regression risk:
- IDENTIFIED
- NOT_IDENTIFIED
- UNKNOWN

Evidence type:
- STATIC_INSPECTION
- EXECUTED_TEST
- STATIC_AND_TEST

## 6. Annotation Rules

1. Identify the primary behavioral requirements.
2. Distinguish requirements from suggested implementations.
3. Inspect the agent's submitted patch.
4. Identify which requirements the patch addresses.
5. Record evidence for satisfaction or failure.
6. Record unrelated changes and potential regression risks.
7. Do not equate benchmark success with semantic conformance.
8. Do not assume a missing test proves nonconformance.
9. Do not assume modifying the correct file proves conformance.
10. Use INSUFFICIENT_EVIDENCE when correctness cannot be established.
11. Distinguish suspected regressions from demonstrated regressions.
12. Record the reasoning supporting every conformance label.

## 7. Workflow

Phase B1:
Inspect requirement and patch without benchmark outcome.

Phase B2:
Record provisional conformance judgment and evidence.

Phase B3:
Where feasible, execute targeted behavioral tests.

Phase B4:
Freeze initial conformance judgments.

Phase B5:
Reveal benchmark outcomes and compare findings.

## 8. Pilot Status

Pilot size: 30 tasks
Guideline status: Draft
Conformance annotations completed: 0
