# CFS Customs Clearance: Associate FDE Capstone (cfs-fde-project)

**Author:** M. ZAIN NASIR

> Fictional case. Crescent Freight Services (CFS), its people, systems, numbers, and data are invented for this course. No real client data, keys, or credentials are stored in this repository.

## Overview
Completed capstone deliverable acting as a Forward Deployed Engineer for Crescent Freight Services (CFS) (900 import shipments/month, 11 declaration clerks, 45 USD/day port demurrage after 5 free days). Covers intake completeness checks, gross/total weight normalization, hard HS-code/tariff validation, human-in-the-loop clerk review, and pilot stop-rule monitoring.

## Key Metrics (from data/)
- Model cost (monthly, 900 shipments): 3,400 tokens in + 470 tokens out per shipment = 3,060,000 input tokens and 423,000 output tokens/month.
  - Small model (1 USD/1M in, 5 USD/1M out): 5.18 USD/mo (doubled buffer: 10.35 USD/mo).
  - Large model (5 USD/1M in, 25 USD/1M out): 25.88 USD/mo (doubled buffer: 51.75 USD/mo).
  - Hosting and tools: 250 USD/mo; one-off build cost: 24,000 USD (shown separately).
- Provider compliance (provider_rules.csv, checked 1 Dec 2026): In-country region if selected by admin; no training on business data; 30-day deletion window; human review required for legal/final decisions.
- Pilot Days 1-3 (pilot_days_1_to_3.csv):
  - Day 1: 32 received, 22 straight through (68.8%), 2 overturned (6.3%), 1 rejected.
  - Day 2: 38 received, 25 straight through (65.8%), 3 overturned (7.9%), 1 rejected.
  - Day 3: 36 received, 24 straight through (66.7%), 5 overturned (13.9%), 2 rejected -> Stop rule (>10%) fires on Day 3; trend is rising.

## Commands
- Activate venv: .\.venv\Scripts\Activate.ps1
- Run tests: pytest build -q
- CLI checks: python .\build\b1_declarations\declarations_stats.py (and b2_labelling, b3_field_accuracy, b4_pilot_monitor)