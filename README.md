[![CI](https://github.com/RoastedHawk/decision-intelligence-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RoastedHawk/decision-intelligence-platform/actions/workflows/ci.yml)
[![Coverage](https://raw.githubusercontent.com/RoastedHawk/decision-intelligence-platform/main/docs/coverage.svg)](./docs/coverage.svg)
[![CodeQL](https://github.com/RoastedHawk/decision-intelligence-platform/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/RoastedHawk/decision-intelligence-platform/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

# Decision Intelligence Platform
[![CI](https://github.com/RoastedHawk/decision-intelligence-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/RoastedHawk/decision-intelligence-platform/actions/workflows/ci.yml) [![CodeQL](https://github.com/RoastedHawk/decision-intelligence-platform/actions/workflows/codeql.yml/badge.svg)](https://github.com/RoastedHawk/decision-intelligence-platform/actions/workflows/codeql.yml)
![coverage](docs/coverage.svg)

## At a Glance
- Purpose: explainable pipeline from user behavior to product actions.
- What you get: architecture, analysis → model → policy, CI, coverage badge.
- Status: CI green; coverage auto‑updated; CodeQL configured.

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt  # if present; tests are zero‑dep
pytest -q
```

## Executive Summary

The Decision Intelligence Platform is an explainable analytics and machine learning system designed to transform user behavior data into actionable product decisions.

The project demonstrates how product teams can combine statistical analysis, predictive modeling, and business rules to create transparent decision systems.

The objective is not to build a black-box prediction model, but to design a system where predictions can be translated into prioritized product actions.

---

# Problem

Product teams often have access to large amounts of behavioral data but lack systems that translate this information into decisions.

Key questions:

- Which users are likely to disengage?
- Which behavioral signals are associated with retention?
- Which users should receive intervention?
- How should limited product resources be prioritized?

This project explores how an AI-assisted decision system can help answer these questions.

---

# Product Objective

Build a decision intelligence system that:

1. Analyzes user behavior patterns.
2. Identifies factors associated with retention.
3. Predicts retention probability.
4. Converts predictions into explainable product recommendations.

---

# System Architecture

![Decision Intelligence Architecture](images/architecture.png)

The system follows a decision pipeline:

```
User Behavioral Data
        |
        v
Feature Analysis
        |
        v
Statistical Evaluation
        |
        v
Retention Prediction Model
        |
        v
Probability Scoring
        |
        v
Business Policy Engine
        |
        v
Recommended Product Action
        |
        v
Experiment Feedback Loop
```

---

## How CI & Badges Work

- CI runs tests with coverage and uploads `coverage.xml`.
- A dedicated job generates and commits `docs/coverage.svg`, keeping the README badge accurate.
- CodeQL runs on pushes/PRs; enable Code Scanning to view alerts under Security.

## Security & Scanning

- CodeQL (SAST) configured; Dependabot monitors Actions and pip.
- No secrets; sample data only.

---

# Analytical Approach

## Exploratory Analysis

The project begins by analyzing user behavior patterns including:

- engagement
- sessions
- revenue
- retention outcomes

The goal is to understand which behaviors are associated with successful product outcomes.

---

## Statistical Analysis

Statistical methods are used to determine whether observed differences are meaningful.

Methods include:

- descriptive statistics
- correlation analysis
- hypothesis testing
- effect size analysis

Example product question:

> Are retained users meaningfully more engaged than non-retained users?

---

## Predictive Modeling

A logistic regression model is used to predict retention probability.

Model inputs:

- sessions
- engagement score
- revenue

Why logistic regression?

- interpretable
- explainable
- appropriate for binary outcomes
- easy to communicate to product stakeholders

The goal is not only prediction accuracy, but understanding how model outputs support decisions.

---

# Decision Intelligence Layer

Machine learning predictions are not treated as final decisions.

The system separates:

```
Prediction:
"What is likely to happen?"

Decision:
"What should we do?"
```

The decision layer converts model outputs into product actions.

Example:

```
Retention Probability
        |
        v
Risk Classification
        |
        v
Business Priority
        |
        v
Recommended Intervention
```

Example actions:

- retention campaign
- onboarding improvement
- engagement recommendation
- no intervention

---

# Product Thinking Principles

## Explainability Over Complexity

The system prioritizes transparent decision-making over unnecessary model complexity.

## Models Support Decisions

Predictions provide information, but business policies determine action.

## Business Context Matters

Risk should be evaluated alongside user value and business impact.

## Experimentation Is Required

Recommendations should be validated through controlled experiments before scaling.

---

# Experiment Design

The next step after prediction is measuring whether interventions improve outcomes.

## Hypothesis

Users receiving targeted interventions will have higher 30-day retention compared with users receiving the standard experience.

## Experiment Structure

Control:

- Existing product experience

Treatment:

- Personalized retention intervention based on decision engine output

## Primary Metric

- 30-day retention rate

## Secondary Metrics

- engagement
- sessions
- revenue
- feature adoption

## Guardrail Metrics

- notification fatigue
- user satisfaction
- opt-out behavior

---

# Key Product Decisions

## Why Use a Rule-Based Decision Layer?

Benefits:

- transparent
- configurable
- easier stakeholder review
- supports rapid iteration

Tradeoff:

- requires ongoing policy refinement

---

## Why Not Use a More Complex Model?

A more advanced model may improve predictive performance but reduce interpretability.

For product systems, understanding why a decision is made is often as important as the prediction itself.

---

# Limitations

Current limitations:

- synthetic dataset
- simplified behavioral features
- no real intervention outcomes
- simulated retention behavior

Future improvements:

- real product event streams
- richer behavioral features
- model monitoring
- human feedback loops
- uplift modeling
- real-time experimentation

---

# Repository Structure

```
decision-intelligence-platform/

├── README.md
├── src/
│   └── data_generation.py
├── notebooks/
│   └── retention_analysis.ipynb
├── docs/
│   ├── system_design.md
│   ├── experiment_design.md
│   └── architecture.dot
├── images/
│   └── architecture.png
└── reports/
```

---

# Key Takeaway

This project demonstrates how product teams can combine statistics, machine learning, and decision frameworks to build explainable systems that translate data into product actions.

The focus is not only predicting outcomes, but designing trustworthy decision systems.

## What’s New

- 2026-12-21 — Added badges and architecture diagram; clarified demo plan.

## Architecture

```mermaid
flowchart LR
  A[Behavioral Events] --> B[Feature Engine]
  B --> C[Retention Model]
  C --> D[Decision Rules]
  D --> E{Intervention}
  E -->|Notify| F[CRM]
  E -->|In-app| G[Guide]
  E -->|Hold| H[No Action]
```
