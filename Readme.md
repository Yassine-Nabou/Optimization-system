# Optimization-Based Resource Allocation System

## Overview

This project implements a resource allocation system where jobs are assigned to machines under capacity constraints. It demonstrates both exact and approximate optimization approaches, highlighting the trade-offs between solution quality and computational performance.

The system is designed to reflect real-world decision-making scenarios where scalability and efficiency are critical.

---

## Problem Description

We consider a set of jobs and machines.

### Jobs
Each job is characterized by:
- Processing time
- Priority
- Deadline (included for extensibility, not currently enforced)

### Machines
Each machine has:
- Capacity (maximum total processing time it can handle)
- Cost per unit of processing time

---

## Objective

Assign each job to exactly one machine while:
- Respecting machine capacity constraints
- Minimizing total assignment cost

---

## Methods

### 1. MILP (Mixed-Integer Linear Programming)

- Formulates the problem as a binary optimization model
- Solved using Pyomo with an external solver (GLPK / Gurobi compatible)
- Guarantees optimal solution (if solved to optimality)

Characteristics:
- High solution quality
- Higher computational cost

---

### 2. Heuristic Approach

- Greedy assignment based on cost and feasibility
- Prioritizes assigning jobs to the cheapest available machine
- Runs in near-instant time

Characteristics:
- Extremely fast
- May produce suboptimal solutions

---

## Project Structure

project/
├── Data_generation.py                # Data generation
├── milp_solver.py          # MILP model (Pyomo)
├── heuristic_solver.py     # Greedy heuristic
├── main.py                 # CLI interface
└── README.md               # Documentation

---

## Installation

Install dependencies:

```bash
pip install pyomo


## Installation
pip install pyomo

(Optional: install GLPK or Gurobi solver)

---

## Usage

MILP:
python main.py --method milp

Heuristic:
python main.py --method heuristic

---

## Results Example

MILP:
Cost: 368.65
Runtime: 0.058s

Heuristic:
Cost: 383.62
Runtime: 0.00002s

---

## Key Insight
MILP gives optimal solutions but is slower.
Heuristic is faster but may be suboptimal.

---

## Extensions
- Add deadlines and penalties
- Add local search improvement
- Load real datasets
- Add visualization

---

## Author
Yassine Nabou
PhD in Systems Engineering
Optimization & Machine Learning