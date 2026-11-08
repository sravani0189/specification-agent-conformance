# Annotation Protocol v2.0
**Project:** From Developer Intent to AI-Generated Code: Evaluating Requirements Quality and Implementation Conformance

**Dataset:** SWE-bench Verified  
**Agent:** SWE-agent + Claude 3.5 Sonnet  
**Target sample:** 100 tasks (30 pilot + 70 additional tasks)  
**Status:** Proposed protocol; pending calibration and researcher approval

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

Each task follows this sequence:

1. Read the original developer problem statement.
2. Extract requirements.
3. Propose requirements-quality scores with justifications.
4. Researcher reviews and confirms the scores.
5. Freeze the requirements assessment.
6. Inspect the agent-generated patch.
7. Conduct available verification.
8. Propose conformance classification with evidence.
9. Researcher reviews and confirms the classification.
10. Freeze the initial conformance assessment.
11. Reveal benchmark outcome.
12. Record agreement or disagreement with the benchmark.

Do not proceed to the next task until the current task's annotation record and evidence status are documented.

## 12. Human Review and AI Assistance

ChatGPT may assist with requirement interpretation, proposed scores, code inspection, verification scripts, and evidence summaries.

AI-generated suggestions must not be represented as independent human annotations.

Researcher review, confirmation, and any independent verification must be recorded separately.

A review-completed flag should reflect actual review of the corresponding assessment, not merely the existence of an annotation.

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

The existing pilot annotations must be reviewed for compatibility with this protocol.

Any substantive change in scoring rules must be documented and applied consistently.

A planned 20-task reannotation exercise will assess annotation consistency.

Reannotation performed by the same researcher should be described as intra-annotator consistency, not inter-annotator agreement.

Independent second-annotator assessments, if obtained, should be analyzed separately.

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
- AI-assisted annotation
- Researcher judgment and possible bias
- Uncertain conformance cases
- Repository-specific context

Association between requirements quality and conformance must not be interpreted as evidence of causation.

## 17. Protocol Status

Version 2.0 is a proposed expansion protocol.

Before full annotation, the researcher must finalize sampling, review compatibility with pilot labels, and approve the protocol.

Changes made after approval must be versioned and documented.
