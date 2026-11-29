# Experiment Tracking

This document defines how experiments are tracked when comparing the O2 baselines (Extractive vs. Generative) and tuning the O3 simplifier.

## What is Recorded
For every experiment run, the following must be logged:
1.  **Date/Time & Author**
2.  **Model Configuration** (e.g., TextRank window size, distilBART generation kwargs).
3.  **Dataset Split** (Fixture vs. PhysioNet Train/Val).
4.  **KPI Results** (ROUGE, Factuality, Readability).
5.  **Qualitative Observations** (Examples of good/bad outputs).

## Comparing O2 Baselines
The primary comparison is between `TextRank` (Extractive) and `distilBART` (Generative).
*   Expectation: Generative will have higher ROUGE-L and better flow but lower Factuality initially.
*   Goal: Tune generative parameters (temperature, beams) and apply the Safety Gate to achieve both high ROUGE and high Factuality.

## Experiment Entry Template

```markdown
### Experiment: [EXP-00X] [Brief Title]
**Date:** YYYY-MM-DD
**Author:** [Name]

#### Configuration
*   Model: `distilBART`
*   Max Length: 256
*   Beams: 4

#### Results on Synthetic Fixture
*   ROUGE-L: 0.32
*   Factuality: 88%
*   Readability: 9.2

#### Observations
The model often truncates the end of long discharge summaries. Readability is still too high; need to strengthen the O3 jargon replacement.
```
