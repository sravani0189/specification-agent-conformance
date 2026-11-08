# Requirements Quality Annotation Guideline
Version: 1.0 (Pilot Draft)
Project: Specification–Agent Conformance
Dataset: SWE-bench Verified
Agent: SWE-agent + Claude 3.5 Sonnet

## 1. Research Objective

Evaluate the quality of natural-language software requirements
and investigate their relationship with AI-agent implementation
outcomes and behavioral conformance.

This guideline covers Phase A: Requirements Quality Annotation.

## 2. Annotation Unit

Each SWE-bench Verified `problem_statement` is one annotation unit.

Annotators must evaluate the original developer requirement
without viewing:
- Agent-generated patches
- Agent execution trajectories
- Benchmark resolution outcomes
- Reference solution patches
- Reference test patches

Use the issue text, including its code examples and expected
behavior. Repository context may be examined only under a
separately documented protocol.

## 3. Scoring Dimensions

Each dimension uses an ordinal scale from 1 to 3.

### A. Clarity

Question: Is the requested behavior understandable?

1 - Low:
The main request is difficult to identify or understand.

2 - Medium:
The main request is understandable, but important wording
or behavioral details remain unclear.

3 - High:
The requested change and intended behavior are clearly
expressed.

### B. Completeness

Question: Is sufficient information provided to identify
the expected behavior?

1 - Low:
Essential behavioral information is missing, preventing
a meaningful determination of the requested change.

2 - Medium:
The main objective is identifiable, but important
behavioral conditions or constraints are unspecified.

3 - High:
The issue provides enough information to identify the
expected behavior without inventing essential requirements.

Do not penalize an issue merely for omitting implementation
details, internal algorithms, or optional examples.

### C. Ambiguity

Question: Could the issue support substantially different
reasonable interpretations?

1 - Low ambiguity:
The intended behavior has one reasonably clear interpretation.

2 - Medium ambiguity:
Some wording or conditions permit alternative interpretations,
but the central objective remains identifiable.

3 - High ambiguity:
Multiple substantially different implementations could
reasonably be justified by the issue text.

IMPORTANT:
Higher ambiguity scores indicate MORE ambiguity.

### D. Verifiability

Question: Can satisfaction of the requested behavior
be determined through observable evidence?

1 - Low:
The issue does not provide an identifiable basis for
checking whether the request has been satisfied.

2 - Medium:
The behavior is partially testable, but important expected
outcomes require interpretation or additional decisions.

3 - High:
The issue specifies observable behavior that can be checked
through tests, inspection, or other reproducible evidence.

A runnable reproduction script is not mandatory.

## 4. General Annotation Rules

Rule 1:
Evaluate the requirement, not the quality of a possible solution.

Rule 2:
Do not use agent success or failure to influence scores.

Rule 3:
Do not assume that longer requirements are better.

Rule 4:
Do not penalize missing implementation details unless they
are essential to determining the requested behavior.

Rule 5:
Treat expected outputs, reproduction examples, and behavioral
descriptions as legitimate requirement evidence.

Rule 6:
Do not treat GitHub issue-template boilerplate as substantive
requirements.

Rule 7:
Distinguish explicit developer requirements from inferred
requirements.

Rule 8:
Record a justification for each annotation, especially when
assigning a medium score.

Rule 9:
If the issue depends on repository conventions that are not
available in the annotation text, document that dependency
instead of inventing missing information.

Rule 10:
If evidence is insufficient to assign a defensible score,
flag the case for review rather than forcing a judgment.

## 5. Pilot Calibration Examples

### P001: matplotlib__matplotlib-23476

Issue:
Figure DPI increases after repeated pickle serialization.

Clarity: 3
Completeness: 3
Ambiguity: 1
Verifiability: 3

Rationale:
Actual and expected DPI values are explicit.
Reproduction code and environment information are provided.
The requested behavior is directly testable.

### P002: django__django-13343

Issue:
FileField deconstruction evaluates callable storage instead
of preserving the original callable reference.

Clarity: 3
Completeness: 3
Ambiguity: 1
Verifiability: 3

Rationale:
The affected API, incorrect behavior, and desired behavior
are explicitly identified.

### P003: django__django-13023

Issue:
DecimalField.to_python() raises TypeError instead of
ValidationError for dictionary values.

Clarity: 3
Completeness: 2 (provisional)
Ambiguity: 1
Verifiability: 3

Rationale:
The central behavior is explicit and testable.
Completeness requires calibration because missing error-message
details may be determined by existing Django conventions.

## 6. Annotation Workflow

Phase A:
1. Read the original problem_statement.
2. Identify the primary requested behavior.
3. Identify relevant constraints and expected outcomes.
4. Score clarity.
5. Score completeness.
6. Score ambiguity.
7. Score verifiability.
8. Record evidence and uncertainty.
9. Save the annotation.

Phase B (separate guideline):
1. Freeze Phase A annotations.
2. Inspect the agent-generated patch.
3. Evaluate implementation conformance.
4. Compare manual judgments with benchmark outcomes.

## 7. Quality Control

The first three annotations are calibration examples.

Before full annotation:
- Review borderline cases.
- Refine unclear scoring definitions.
- Reassess provisional labels.
- Freeze the guideline version.

For a formal multi-annotator study, independently annotate
an overlapping sample and assess agreement.

## 8. Current Status

Guideline version: 1.0
Status: Pilot draft, not finalized
Calibration tasks: P001, P002, P003
Remaining pilot tasks: 27

No causal relationship between requirement quality and
agent performance has yet been established.

---

## 9. Version 1.1 Refinements

Status: Pilot calibration draft

### 9.1 Completeness

Evaluate whether the issue provides sufficient information to
identify the expected observable behavior.

Do not lower completeness scores solely because:
- No implementation algorithm is provided.
- No source-code location is identified.
- No reproduction script is included.
- The issue references established repository behavior.
- The issue references an external technical standard.

Assign a medium or low score only when missing information
materially affects the determination of expected behavior.

### 9.2 Ambiguity

Distinguish behavioral ambiguity from implementation freedom.

Different possible implementations do not necessarily indicate
an ambiguous requirement.

Assign higher ambiguity scores only when two or more
substantially different expected behaviors are reasonably
supported by the available requirement text.

Record the competing interpretations in annotation notes.

### 9.3 External Context

Use the following context classifications:

SELF_CONTAINED:
The expected behavior can be determined from the issue alone.

REPOSITORY_DEPENDENT:
Understanding expected behavior requires existing repository
conventions, APIs, or documentation.

STANDARD_DEPENDENT:
Understanding expected behavior requires an external standard.

MIXED:
More than one external context source is essential.

These classifications are descriptive and do not automatically
reduce requirements-quality scores.

During Phase A, do not inspect reference patches, agent patches,
trajectories, or benchmark outcomes.

### 9.4 Calibration Review

P001 and P002:
Retain provisional scores pending independent review.

P003:
Reconsider whether missing error-message details are essential
to the requested ValidationError behavior.

P004:
Determine whether the existing skip_checks mechanism resolves
the apparent uncertainty about scope and behavior.

P005:
Determine whether the referenced RFC sufficiently defines the
requested quoting behavior.

Do not change these scores automatically.

### 9.5 Annotation Decision Rule

For each task:

1. Identify the primary requested observable behavior.
2. Identify explicit conditions and constraints.
3. Determine whether essential behavioral information is missing.
4. Identify any genuinely competing interpretations.
5. Determine whether the behavior can be verified.
6. Record context dependencies and evidence.
7. Assign provisional scores.
8. Flag uncertain cases for review.

Version 1.1 remains a draft until calibration is completed.
