# Project discovery brief

## JD pain point and stakeholder workflow

The role asks for governed data, dashboard-ready KPI reporting, customer journey analytics, deep dives, root-cause research, and executive presentations. Journey Analytics, Data Governance, Service Operations, and executive stakeholders need a common evidence chain: customer context → journey event → service exception → governed metric → action.

## Decision supported

Decide where to intervene in a cross-channel customer journey and whether the supporting KPI evidence is sufficiently governed for leadership use.

## Data-generating process and assumptions

This pack uses deterministic synthetic profiles, stage events, service cases, metric definitions, and a source registry. The generator intentionally makes identity review and document mismatch inspectable root-cause candidates. It does not emulate a real bank, customer population, or any JPMorganChase system.

## Artifact alternatives considered

A standalone Tableau-style dashboard would demonstrate visualization but make data lineage, metric definitions, SQL checks, and reproducibility secondary. A generic data-quality lab would underrepresent customer segmentation and journey diagnosis. The selected analysis pack combines analytical outputs, governance evidence, a concise executive point of view, and rendered visuals.

## Why this format fits

For a quantitative analytics role, the credible signal is an inspectable workflow: source-style data, reproducible Python generation, portable SQL checks, metric ownership, root-cause evidence, and recommendations. Visual evidence makes the findings quickly reviewable without turning the work into a thin dashboard mockup.

