
# MagnetAgent

## Autonomous Multi-Agent AI System for Rare-Earth-Free Magnet Discovery

MagnetAgent is a **multi-agent autonomous AI discovery framework** designed to identify promising **rare-earth-free permanent magnet materials** using surrogate physics evaluation, multi-objective optimization, and active learning. The system demonstrates how agentic AI can automate scientific discovery workflows without requiring expensive Density Functional Theory (DFT) simulations.

This project explores the intersection of:

* AI for Scientific Discovery
* Multi-Agent Systems
* Materials Informatics
* Optimization Systems
* Autonomous Research Agents

---

# Project Motivation

Rare-earth permanent magnets such as NdFeB dominate modern technology but suffer from:

* Supply chain risk
* High cost
* Environmental mining impact
* Geopolitical dependence

This project investigates whether an **autonomous AI system can intelligently search for alternative magnetic materials** using stability-constrained exploration and learning-driven candidate generation.

Instead of expensive physics simulations, this system demonstrates a **surrogate discovery pipeline** capable of:

* Generating material candidates
* Filtering unstable compositions
* Estimating magnetic potential
* Learning promising chemistry patterns
* Optimizing discovery strategy

---

# Key Features

### Autonomous Discovery Pipeline

Multi-stage candidate evaluation from proposal to ranking.

### Multi-Agent Architecture

Specialized agents collaborate to perform discovery tasks.

### Stability-First Screening

Candidates filtered using surrogate convex hull scoring.

### Magnetic Performance Evaluation

Magnetic score estimation from composition heuristics.

### Multi-Objective Optimization

Pareto frontier selection of best candidates.

### Active Learning Strategy

Balances exploration vs exploitation.

### Knowledge Memory

Stores past candidates to guide future discovery.

### Research Analytics

Automatic reports and candidate analysis.

---

# System Architecture

The system follows an autonomous research loop:

```
Proposal Agent
     ↓
Fast Filter Agent
     ↓
Stability Agent
     ↓
Magnetic Agent
     ↓
Coordinator Agent
     ↓
Active Learning Agent
     ↓
Pareto Selection
     ↓
Database Memory
```

---

# Agent Descriptions

## Proposal Agent

Generates new material compositions using controlled random exploration.

## Fast Filter Agent

Performs basic sanity checks and removes obviously poor candidates.

## Stability Agent

Estimates thermodynamic feasibility using surrogate hull scoring.

## Magnetic Agent

Estimates magnetic potential based on transition metal composition.

## Coordinator Agent

Learns which elements appear in successful candidates.

## Active Learning Agent

Adjusts exploration strategy using past discoveries.

## Pareto Optimization Module

Selects candidates balancing stability and magnetism.

## Candidate Database

Stores all evaluated materials for learning and reproducibility.

---

# Project Structure

```
magnet_agent_project/

agents/
proposal_agent.py
fast_filter_agent.py
stability_agent.py
magnetic_agent.py
coordinator_agent.py
active_learning_agent.py

pipeline/
evaluation_pipeline.py

memory/
database.py

utils/
analytics.py
pareto.py

experiments/
run_discovery.py

configs/

results/

README.md
requirements.txt
.gitignore
```

---

# Installation

Clone repository:

```
git clone https://github.com/YOUR_USERNAME/magnet-agent-discovery.git

cd magnet-agent-discovery
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# Requirements

```
Python 3.10+
numpy
pandas
matplotlib
sqlite3
```

---

# How to Run

Run the discovery experiment:

```
py -m experiments.run_discovery
```

System will:

Generate candidates
Evaluate stability
Evaluate magnetism
Rank candidates
Export reports

---

# Outputs Generated

The system automatically produces:

results.csv
Full candidate evaluations

top_candidates.csv
Best performing materials

discovery_report.txt
Summary of findings

pareto_frontier.txt
Multi-objective optimal candidates

explanations.txt
Agent reasoning insights

analytics plots
Performance visualization

---

# Example Output

Example candidate evaluation:

```
{'Co': 22, 'Mn': 32, 'Ti': 44}

Structure: DO22
Stability: Stable
Hull Score: 8.33
Magnetic Score: 34.8
Final Score: 63.69
```

---

# Research Methodology

The discovery system follows a surrogate scientific pipeline:

### Candidate Generation

Controlled random search over transition metal compositions.

### Stability Screening

Proxy convex hull estimation using heuristic scoring.

### Magnetic Evaluation

Magnetic potential estimated from composition weights.

### Learning Loop

Coordinator updates element importance.

### Optimization Strategy

Pareto selection identifies best trade-offs.

### Knowledge Retention

Database prevents rediscovery and improves search.

---

# Current Limitations

This is a research prototype and does not yet include:

Real DFT calculations
Phonon stability
SOC magnetic anisotropy
Materials Project integration
Crystal structure generation

These are planned future extensions.

---

# Future Work

Planned improvements:

Materials Project API integration
Real formation energy comparison
Structure-aware proposal generation
ML stability predictors
Graph neural network scoring
Literature validation
DFT validation pipeline

Long term vision:

Fully autonomous AI scientist for materials discovery.

---

# Research Contribution

This project demonstrates:

Agent-based scientific discovery
Surrogate stability evaluation
Autonomous research pipelines
AI-driven candidate optimization
Learning-guided exploration

The work contributes toward **Agentic AI for Science**.

---

# Use Cases

AI research projects
Scientific automation studies
Materials discovery exploration
Optimization research
Autonomous AI experimentation

---

# Contributing

Contributions are welcome.

Possible contributions:

New agents
Better scoring models
Database integration
Optimization improvements
Visualization upgrades

Steps:

Fork repository
Create feature branch
Commit changes
Submit pull request

---

# License

Free to use for research and educational purposes.

---

# Author

P.Yashwanth Varma

B.Tech Computer Science (Data Science)
AI Systems | Data Science | Autonomous AI Research

---

# Citation (if used in research)

If this project helps your research:

```
Penmetsa Yashwanth Varma. MagnetAgent: Autonomous Multi-Agent AI System for Rare-Earth-Free Magnet Discovery. 2026.
```

---

# Final Note

This project represents an exploration into how **autonomous AI systems can assist scientific discovery** by combining multi-agent reasoning, optimization, and learning-driven search strategies.

---

# Project Status

Active Research Prototype

Future versions planned with real materials database integration.

---

