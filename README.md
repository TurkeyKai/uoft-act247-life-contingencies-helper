# UofT ACT247 / ACT348 Life Contingencies Helper

[![CI](https://github.com/TurkeyKai/uoft-act247-life-contingencies-helper/actions/workflows/ci.yml/badge.svg)](https://github.com/TurkeyKai/uoft-act247-life-contingencies-helper/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-orange.svg)](LICENSE)

Interactive Python & offline HTML study helper for **University of Toronto ACT247 / ACT348 (Life Contingencies)** and **SOA FAM-L / ALTAM** by **Kai Teng**.

## Features
- **Makeham Mortality Table & Commutation Functions** ($l_x, d_x, q_x, D_x, N_x, C_x, M_x$)
- **Fractional Age Assumptions**: Uniform Distribution of Deaths (UDD) vs. Constant Force (CF)
- **Net Premium Reserves (${}_t V_x$)**: Cross-checks Prospective formula against Fackler/Thiele Recursion to $10^{-9}$
- **Joint-Life & Last-Survivor Valuation**: Computes $A_{xy}$ and $A_{\overline{xy}}$ verifying $A_{xy} + A_{\overline{xy}} = A_x + A_y$

## Quick Start
```bash
PYTHONPATH=src python3 -m act247_helper --age 40 --partner-age 38 --rate 0.05
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
