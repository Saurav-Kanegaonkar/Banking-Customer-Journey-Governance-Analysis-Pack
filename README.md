# Banking Customer Journey Governance Analysis Pack

## Motivation

I built this because customer-journey KPIs are only decision-ready when leaders can trace them to governed definitions, source tables, and root-cause evidence. A low conversion rate without reliable stage lineage can send operations teams toward the wrong intervention.

## What this project is

A reproducible quantitative analytics pack that joins synthetic customer profiles, journey-stage events, service cases, and a metric registry to diagnose journey friction while preserving metric ownership and data-quality controls.

## Why this problem matters

Customer journeys cross digital, branch, and service channels. Leaders need an executive-ready view of completion, segment variation, escalation pressure, and resolution time, but they also need to know the definitions and checks behind those metrics before acting on them.

## Data and evidence used

The repository contains deterministic synthetic demonstration data—4,000 journey events, 1,500 customer profiles, 340 service cases, 14 governed metric definitions, and a source registry. It is designed to model a realistic analytics workflow without using customer or proprietary company data. Field-level details are in [data_dictionary.md](data_dictionary.md).

## How the analysis works

`scripts/build_analysis.py` creates the source-style tables and then derives completion by stage and customer segment, exception pressure, and quality-check results. [analysis/sql_checks.sql](analysis/sql_checks.sql) provides portable validation queries for the governed metric layer.

## Rendered evidence

![Stage completion chart](docs/images/stage-completion.svg)

The identity-review stage is the lowest-completion stage in the demonstration set, making it the focal point for root-cause investigation.

![Segment completion chart](docs/images/segment-completion.svg)

Segment-level completion differences help focus intervention design without treating all customers as one population.

![Exception pressure chart](docs/images/exception-pressure.svg)

Document mismatch is the leading serviceable exception, suggesting a targeted handoff diagnostic before expanding broader journey changes.

## What the analysis says

The lowest stage completion, segment variation, and exception mix should be interpreted together. The demonstration analysis points to identity review as the highest-priority intervention point and to metric governance as a prerequisite for recurring KPI reporting. See [executive findings](analysis/executive_findings.md) and the generated [summary](analysis/outputs/summary.md).

## Recommendations

1. Add a document-mismatch diagnostic at the identity-review handoff and review stage completion and escalation rate weekly.
2. Publish a single owned definition for completion, with source-to-customer lineage checks before executive distribution.
3. Test clearer eligibility guidance for the lowest-performing segment; measure completion as the primary outcome and resolution time as a guardrail.

## Repository structure

```text
data/                 Source-style synthetic tables
analysis/             Analysis plan, SQL checks, findings, and generated outputs
scripts/              Reproducible Python generator and analysis
docs/images/          Rendered analytical evidence
```

## How to run or inspect

Requires Python 3.11+ and no third-party packages.

```bash
python3 scripts/build_analysis.py
```

Then inspect `analysis/outputs/`, the rendered evidence above, and the SQL checks. The build is deterministic using a fixed random seed.

## Caveats and limitations

This is a synthetic demonstration intended to show an analytics, governance, and root-cause workflow. It does not represent production systems, operational performance, customer behavior, or results at JPMorganChase. The data excludes PII, financial balances, and regulated-decision use cases.

