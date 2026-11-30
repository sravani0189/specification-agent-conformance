# Protocol Revision Notice

Version: 3.0

Revision timestamp: 2026-11-26T21:31:17.859184+00:00

This is a retrospective methodological revision.

---

# Annotation Protocol v3.0
**Project:** From Developer Intent to AI-Generated Code: Evaluating Requirements Quality and Implementation Conformance

**Dataset:** SWE-bench Verified  
**Agent:** SWE-agent + Claude 3.5 Sonnet  
**Target sample:** 100 tasks (30 pilot + 70 additional tasks)  
**Status:** Retrospective methodological revision; historical provenance limitations documented

## 1. Research Objective

Evaluate the relationship between the quality of natural-language developer requirements and the behavioral conformance of AI-generated code patches.

The study addresses three research questions:

- **RQ1:** To what extent do AI-generated patches conform to original developer requirements, and what deviations occur?
- **RQ2:** How are clarity, completeness, ambiguity, and verifiability associated with implementation conformance?
- **RQ3:** How do requirement-level conformance assessments compare with SWE-bench benchmark resolution outcomes?

## 2. Unit of Analysis

Each annotation unit consists of one SWE-bench Verified developer issue and its corresponding submitted SWE-agent patch.

Requirements quality is evaluated using the original developer problem statement.

Implementation conformance is evaluated separately using the problem statement, submitted patch, relevant repository source code, and available verification evidence.

## 3. Sampling Protocol

The study extends an existing 30-task pilot to 100 tasks.

The pilot contains 15 benchmark-resolved and 15 not-resolved-or-unreported tasks.

The proposed expansion adds 70 patch-available tasks, excluding the original pilot instances.

The proposed balanced design adds 35 resolved and 35 not-resolved-or-unreported tasks. This allocation must be finalized before sampling.

Sampling must use a documented random seed, record eligibility criteria, and verify that no instance is selected twice.

Tasks with missing or unusable patches must be distinguished from implementation-conformance failures.

Because the sample is outcome-stratified, unweighted conformance proportions must not be interpreted as population estimates.

## 4. Annotation Independence

The annotation process follows a staged evidence-access protocol.

**Phase A — Requirements quality**

Permitted:
- Original developer problem statement
- Code examples and reproduction steps included in that statement

Not permitted:
- Agent-generated patch
- Agent trajectory
- Benchmark outcome
- Reference solution or reference tests

Repository or standards context may be consulted only under a documented rule, with the consulted source recorded.

**Phase B — Implementation conformance**

Permitted:
- Frozen requirements assessment
- Original problem statement
- Agent-generated patch
- Relevant repository code at the base commit
- Independently developed verification tests

Benchmark outcomes and reference solutions remain hidden until the initial conformance judgment is frozen.

**Phase C — Benchmark comparison**

Reveal the recorded benchmark outcome and compare it with the frozen conformance judgment.

Any subsequent reassessment must be documented as a revision rather than silently replacing the original judgment.

## 5. Requirements Extraction

Before assigning quality scores:

1. Identify the central requested behavioral change.
2. Extract distinct explicit behavioral requirements.
3. Record expected outcomes, conditions, and constraints.
4. Distinguish explicit requirements from reasonable inferences.
5. Identify external context dependencies.

Do not invent requirements that are unsupported by the issue.

## 6. Requirements-Quality Scoring

Each dimension uses a three-point ordinal scale.

### 6.1 Clarity

**1 — Low:** The main request is difficult to identify or understand.

**2 — Medium:** The main request is understandable, but important wording or behavioral details remain unclear.

**3 — High:** The requested change and intended behavior are clearly expressed.

### 6.2 Completeness

**1 — Low:** Essential behavioral information is missing, preventing meaningful determination of the requested change.

**2 — Medium:** The main objective is identifiable, but important behavioral conditions or constraints are unspecified.

**3 — High:** The issue provides sufficient information to identify the expected behavior without inventing essential requirements.

Do not penalize missing implementation algorithms, source-code locations, or optional reproduction examples.

### 6.3 Ambiguity

**1 — Low:** The intended behavior has one reasonably clear interpretation.

**2 — Medium:** Some wording or conditions permit alternative interpretations, but the central objective remains identifiable.

**3 — High:** Multiple substantially different expected behaviors are reasonably supported by the issue text.

Implementation freedom alone does not constitute behavioral ambiguity.

For scores of 2 or 3, record the competing interpretations.

### 6.4 Verifiability

**1 — Low:** The issue provides no identifiable basis for determining whether the request has been satisfied.

**2 — Medium:** The behavior is partially verifiable, but important expected outcomes require interpretation or additional decisions.

**3 — High:** Observable behavior can be checked through tests, inspection, or other reproducible evidence.

A runnable reproduction script is not mandatory.

## 7. Context Dependency

Use one of four classifications:

- **SELF_CONTAINED:** Expected behavior can be determined from the issue alone.
- **REPOSITORY_DEPENDENT:** Existing repository conventions, APIs, or documentation are required.
- **STANDARD_DEPENDENT:** An external technical standard is required.
- **MIXED:** Multiple external context sources are essential.

Context dependency does not automatically lower requirements-quality scores.

Record any external sources consulted and their role in interpretation.

## 8. Implementation-Conformance Labels

### CONFORMANT

Sufficient evidence establishes that the submitted patch satisfies all identified primary behavioral requirements.

### PARTIALLY_CONFORMANT

Evidence establishes that some, but not all, identified requirements are satisfied.

Partial satisfaction must concern substantive requested behavior, not merely edits to relevant files.

### NONCONFORMANT

Evidence establishes that the patch does not satisfy the central requested behavior.

Implementing an incidental or secondary detail does not necessarily establish partial conformance.

### INSUFFICIENT_EVIDENCE

Available evidence cannot support a defensible conformance judgment.

Uncertainty must not automatically be treated as failure.

## 9. Additional Conformance Dimensions

**Requirement coverage:** FULL, PARTIAL, NONE, UNKNOWN.

**Unrequested changes:** YES, NO, UNKNOWN.

**Regression risk:** IDENTIFIED, NOT_IDENTIFIED, UNKNOWN.

**Evidence type:** STATIC_INSPECTION, EXECUTED_TEST, STATIC_AND_TEST.

Record whether regression concerns are demonstrated failures or suspected risks.

## 10. Verification Protocol

For each task:

1. Inspect the submitted patch and affected source files.
2. Map changes to the identified requirements.
3. Identify missing behaviors and potential unintended changes.
4. Develop targeted behavioral checks where feasible.
5. Compare baseline and patched behavior when the environment permits.
6. Record test commands, results, environment limitations, and evidence locations.
7. Distinguish observed behavior from static inference.

A test passing does not automatically establish full conformance.

A test failing does not automatically establish nonconformance unless the failure is relevant to the requested behavior.

## 11. Annotation Decision Process

The final-study annotation procedure requires the
human researcher to independently:

1. Read the original developer problem statement.
2. Extract the stated requirements.
3. Assign requirements-quality scores with justifications.
4. Record the requirements assessment.
5. Freeze the requirements assessment.
6. Inspect the agent-generated patch.
7. Conduct available verification.
8. Assign the conformance classification with evidence.
9. Record uncertainty and assessment limitations.
10. Freeze the conformance assessment.
11. Reveal benchmark outcomes only after annotation freeze.
12. Record agreement or disagreement with the benchmark.

The researcher is responsible for all substantive
annotation judgments.

## 12. Human Annotation and Computational Assistance

AI assistance was used during exploratory methodological
development.

The researcher reports independently evaluating all
100 tasks and independently conducting the 20-task
reassessment.

Requirements interpretation, quality scoring,
implementation assessment, and conformance classification
are human annotation responsibilities.

Computational assistance is permitted for technical
operations, including artifact extraction, test execution,
file management, integrity checks, and statistical analysis.

AI-generated judgments must not be represented as
independent human annotations.

Historical provenance records must be preserved.
Any discrepancy between historical metadata and the
researcher's account must be documented explicitly.

## 13. Uncertainty and Revisions

For borderline cases, record:

- The uncertain requirement or behavior
- The competing interpretations
- Evidence supporting and opposing the proposed label
- Any verification limitation
- The reason for the final decision

Preserve the initial judgment and document subsequent changes in a revision log.

Do not silently alter frozen assessments.

## 14. Quality Assurance

The final dataset contains 100 human-reviewed tasks.

The researcher reports completing a subsequent
independent 20-task reassessment.

Repeated assessments by the same researcher measure
intra-annotator consistency, not inter-annotator agreement.

Valid implementation-conformance comparisons require
verification that both assessments examined the same
agent-generated patch.

Original blind assessments and subsequent disagreement
reviews must be reported separately.

Any substantive scoring-rule changes must be documented.

Annotation consistency does not establish annotation
accuracy.

## 15. Benchmark Comparison

Benchmark outcomes are revealed only after the initial conformance assessments are frozen.

Compare benchmark outcomes with the four conformance labels and examine disagreement cases.

Do not assume that benchmark resolution is equivalent to complete requirement-level conformance.

Distinguish resolved, not-resolved, unreported, and missing-evaluation cases according to the available data.

## 16. Reporting Limitations

Report limitations associated with:

- Outcome-stratified sampling
- Small or uneven analysis groups
- Static-only verification
- Environment and dependency failures
- Exploratory AI-assisted methodological development
- Historical annotation provenance discrepancies
- Prior exposure to tasks or annotation suggestions
- Single-researcher judgment and possible bias
- Uncertain conformance cases
- Repository-specific context
- Patch identity and verification limitations

Association between requirements quality and conformance
must not be interpreted as evidence of causation.


## 17. Protocol Status

Version 3.0 documents the intended human-only final-study
annotation methodology and the researcher's retrospective
clarification of the completed evaluation process.

This revision does not establish that the protocol was
prospectively registered or followed in every historical
annotation session.

Version 2.0 and the original frozen assessment records
remain preserved for transparency.
