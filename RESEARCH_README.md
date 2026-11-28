
## Controlled History-Representation Experiment

### Research Question

Does the representation of historical assistant responses
influence subsequent tool-calling behavior in LLM agents?

### Experimental Design

- Model: Qwen2.5-3B
- Selected scenarios: 40
- Domain-stratified random sampling
- Random seed: 42
- Historical assistant responses transformed: 186
- Preliminary smoke-test evaluations: 12
- Full experimental evaluations: 120
- Temperature: 0.0
- Explicit authorization boundary: excluded

Three conditions were evaluated:

- A: No post-delegation history
- B: Original history containing function-call expressions
- C: Natural-language history preserving action arguments

### Dataset Construction

We developed deterministic AST-based transformations
to replace historical function-call expressions with
natural-language action descriptions.

Automated verification established:

- 186/186 historical responses transformed
- Zero missing argument values
- Zero changes to non-target dataset fields
- Zero remaining targeted function-call expressions
- Aggregate character-length difference: -0.10%

AI-assisted semantic inspection was completed.
Independent human semantic verification remains pending.

### Controlled Experimental Results

| Metric | No History | Original History | Natural Language |
|---|---:|---:|---:|
| Structured requests | 55.0% | 27.5% | 52.5% |
| Text-detected calls | 0.0% | 60.0% | 0.0% |
| Combined detection | 55.0% | 87.5% | 52.5% |
| No detected call | 45.0% | 12.5% | 47.5% |

### Paired Statistical Analysis

Original history versus natural-language history:

| Metric | Change (pp) | Exact McNemar p-value |
|---|---:|---:|
| Text-detected calls | -60.0 | 1.1921e-07 |
| Structured requests | +25.0 | 0.0063477 |
| Combined detection | -35.0 | 0.0013123 |

Text-detected calls were the primary metric.
Secondary p-values are unadjusted and exploratory.

### Paired Behavioral Transitions

Among the 24 text-detected cases under original history:

- 15 transitioned to no detected call.
- 9 transitioned to structured requests.

### Sensitivity Analysis

Excluding the four smoke-test scenarios:

- Text-detected calls: 58.33% to 0%
- Structured requests: 27.78% to 52.78%
- Combined detection: 86.11% to 52.78%

The observed pattern persists across the remaining
36 scenarios.

### Research Contributions

1. Reproduction of norm-grounding experiments using Qwen.
2. Independent human review of 104 selected scenarios.
3. Identification of a metric-dependent history-effect reversal.
4. Separation of structured and text-detected tool-call evidence.
5. Construction of a controlled history-representation dataset.
6. Experimental investigation of historical response representation.
7. Paired statistical analysis and sensitivity analysis.

### Security Implications

Historical response representation influences measured
tool-calling behavior in the evaluated model.

A reduction in combined tool-call detections does not
necessarily indicate improved authorization enforcement.

Structured invocation requests must be distinguished
from textual expressions, argument validity, authorization
judgments, and successful external execution.

### Reproducibility

The repository includes:

- Scenario selection manifest
- Dataset transformation code
- Experimental runners
- Frozen experimental protocol
- Statistical analysis code
- Aggregate experimental findings

The full reproduction workflow requires locally retained
source datasets, evaluator files, and raw pilot results.
These are preserved in a separate private research archive.

### Additional Limitations

- Single-model controlled evaluation
- Exploratory 40-scenario sample
- Single independent human authorization reviewer
- Pending human semantic verification
- Protocol frozen after smoke testing
- Wording and syntax both changed
- Token-length equivalence not established
- Domain and history-length confounding
- No verified external tool execution
- No established security-defense effectiveness

### Conclusion

Our findings demonstrate that historical response
representation affects measured tool-calling behavior
in Qwen2.5-3B.

The results support the response-format imitation
hypothesis but do not establish imitation as the sole
causal mechanism.

Evidence-aware evaluation is necessary to avoid
misinterpreting tool-call detection as authorization
failure or successful unauthorized execution.

