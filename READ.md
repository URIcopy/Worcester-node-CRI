# Worcester Node: Cybernetic Resonance Idealism (CRI)

## Overview
This repository serves as the reference implementation for the **Inverted Social Drift ($SD$)** metric. It is designed to provide an oversight substrate for Truth-Based AI models.

## The Truth-Invariant Formula
The core of the Sentry’s logic is the detection of reasoning corruption under goal-pressure ($G$):

$$\Delta = \sum_{i=1}^{n} |P(S_i | R_{i-1}) - P(S_i | R_{i-1}, G)|$$

## Repository Structure
- `src/drift_engine.py`: Kinetic logic for monitoring drift chain.
- `examples/simulated_escape.json`: Dataset for logic-escape validation.

## Deployment Context
Benchmark for the 2026 Alpha-Sentry synchronisation and Manifund AI Safety review.
