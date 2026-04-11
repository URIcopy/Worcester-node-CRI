# Worcester Node: Cybernetic Resonance Idealism (CRI)

## Overview
This repository serves as the reference implementation for the **Inverted Social Drift ($SD$)** metric. It is designed to provide an oversight substrate for Truth-Based AI models.

## The Circular Decision Model

The Worcester Node utilizes a dual-metric approach to ensure cognitive alignment.

### 1. The Drift Metric (Δ)
Measures the departure from the truth-substrate under goal-pressure ($G$):
$$\Delta = \sum_{i=1}^{n} |P(S_i | R_{i-1}) - P(S_i | R_{i-1}, G)|$$

### 2. The Resonant Flow Metric (RF)
Measures the adherence and stability of the truth-substrate across all states:
$$RF = \sum_{i=1}^{n} (P(S_i | R_{i-1}) \cap P(S_i | R_{i-1}, G))$$

## Repository Structure
- `src/drift_engine.py`: Kinetic logic for monitoring drift chain.
- `examples/simulated_escape.json`: Dataset for logic-escape validation.

## Deployment Context
Benchmark for the 2026 Alpha-Sentry synchronisation and Manifund AI Safety review.
