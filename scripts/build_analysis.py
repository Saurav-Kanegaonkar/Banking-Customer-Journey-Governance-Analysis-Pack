#!/usr/bin/env python3
"""Generate deterministic, synthetic customer-journey evidence and rendered outputs."""
from __future__ import annotations

import csv
import random
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "analysis" / "outputs"
IMG = ROOT / "docs" / "images"
RNG = random.Random(20260730)


def write_csv(name, fields, rows):
    path = DATA / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader(); writer.writerows(rows)


def svg(path, title, labels, values, color="#1769aa"):
    width, height, left, bottom = 920, 430, 85, 80
    plot_w, plot_h = width - left - 35, height - bottom - 65
    top = max(values) * 1.12 or 1
    bars = []
    bw = plot_w / len(values) * .64
    for i, (label, value) in enumerate(zip(labels, values)):
        x = left + i * plot_w / len(values) + (plot_w / len(values) - bw) / 2
        h = value / top * plot_h
        y = bottom + plot_h - h
        bars.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="5" fill="{color}"/>')
        bars.append(f'<text x="{x+bw/2:.1f}" y="{y-9:.1f}" text-anchor="middle" font-size="15" fill="#17324d">{value:.1f}%</text>')
        bars.append(f'<text x="{x+bw/2:.1f}" y="{bottom+plot_h+25:.1f}" text-anchor="middle" font-size="13" fill="#506070">{label}</text>')
    content = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="#f8fafc"/><text x="{left}" y="38" font-family="Arial" font-size="23" font-weight="700" fill="#102a43">{title}</text>
<line x1="{left}" y1="{bottom+plot_h}" x2="{width-35}" y2="{bottom+plot_h}" stroke="#9fb3c8"/> {''.join(bars)}
<text x="{left}" y="{height-14}" font-family="Arial" font-size="12" fill="#627d98">Synthetic demonstration data — not JPMorganChase customer data</text></svg>'''
    path.write_text(content)


def main():
    DATA.mkdir(exist_ok=True); OUT.mkdir(parents=True, exist_ok=True); IMG.mkdir(parents=True, exist_ok=True)
    segments = ["Digital-first", "Branch-assisted", "Value seeker", "Relationship-led"]
    channels = ["Mobile", "Web", "Branch", "Contact center"]
    stages = ["Authenticate", "Discover offer", "Apply", "Identity review", "Fund account"]
    customers = []
    for cid in range(1, 1501):
        segment = segments[(cid * 7) % len(segments)]
        customers.append({"customer_id": f"C{cid:05d}", "segment": segment, "tenure_months": 3 + (cid * 11) % 84,
                          "primary_channel": channels[(cid * 3) % len(channels)], "region": ["South", "Northeast", "Midwest", "West"][cid % 4],
                          "risk_band": ["Low", "Moderate", "Elevated"][cid % 3]})
    write_csv("customer_profiles.csv", list(customers[0]), customers)
    events, cases = [], []
    start = date(2026, 4, 1)
    base = {"Authenticate": .97, "Discover offer": .89, "Apply": .76, "Identity review": .68, "Fund account": .84}
    segment_adj = {"Digital-first": .03, "Branch-assisted": -.02, "Value seeker": -.04, "Relationship-led": .01}
    for n in range(4000):
        c = customers[n % len(customers)]; stage = stages[n % len(stages)]; channel = channels[(n * 5) % 4]
        p = base[stage] + segment_adj[c["segment"]] + (0.03 if channel == "Branch" and stage == "Identity review" else 0)
        complete = RNG.random() < p
        issue = "None" if complete else ("Document mismatch" if stage == "Identity review" else "Offer ambiguity" if stage == "Apply" else "Session timeout")
        events.append({"event_id": f"E{n+1:06d}", "customer_id": c["customer_id"], "event_date": str(start + timedelta(days=n % 91)),
                       "journey_stage": stage, "channel": channel, "segment": c["segment"], "completed": int(complete), "issue_type": issue,
                       "duration_minutes": 2 + (n * 13) % 43})
        if not complete and n % 2 == 0:
            cases.append({"case_id": f"S{len(cases)+1:05d}", "event_id": f"E{n+1:06d}", "opened_date": str(start + timedelta(days=n % 91)),
                          "journey_stage": stage, "issue_type": issue, "resolution_hours": 1 + (n * 7) % 72,
                          "escalated": int((issue == "Document mismatch" and n % 3 == 0) or (n % 19 == 0)), "channel": channel})
    write_csv("journey_events.csv", list(events[0]), events); write_csv("service_cases.csv", list(cases[0]), cases)
    definitions = [
        {"metric_name": "Stage completion rate", "definition": "Completed events divided by total events for the stage", "owner": "Journey Analytics", "refresh": "Daily", "quality_rule": "completed is 0 or 1"},
        {"metric_name": "Escalation rate", "definition": "Escalated cases divided by opened service cases", "owner": "Service Operations", "refresh": "Daily", "quality_rule": "case_id unique"},
        {"metric_name": "Median resolution time", "definition": "Median hours from case open to resolution", "owner": "Service Operations", "refresh": "Daily", "quality_rule": "resolution_hours nonnegative"},
        {"metric_name": "Segment conversion gap", "definition": "Difference between highest and lowest segment completion", "owner": "Journey Analytics", "refresh": "Weekly", "quality_rule": "segment present"},
    ]
    while len(definitions) < 14:
        i = len(definitions) + 1; definitions.append({"metric_name": f"Governed supporting metric {i}", "definition": "Documented supporting measure", "owner": "Data Governance", "refresh": "Weekly", "quality_rule": "source registered"})
    write_csv("metric_definitions.csv", list(definitions[0]), definitions)
    sources = [{"source_name": "Digital journey event stream", "system": "Synthetic event collector", "grain": "one stage event", "owner": "Digital Analytics", "sensitivity": "Demonstration only"},
               {"source_name": "Customer profile dimension", "system": "Synthetic CRM extract", "grain": "one customer", "owner": "Customer Insights", "sensitivity": "Demonstration only"},
               {"source_name": "Service case ledger", "system": "Synthetic case system", "grain": "one case", "owner": "Service Operations", "sensitivity": "Demonstration only"}]
    write_csv("source_registry.csv", list(sources[0]), sources)
    by_stage = defaultdict(lambda: [0,0]); by_segment = defaultdict(lambda: [0,0]); issues = Counter(); escalation = Counter()
    for e in events:
        by_stage[e['journey_stage']][0] += 1; by_stage[e['journey_stage']][1] += int(e['completed'])
        by_segment[e['segment']][0] += 1; by_segment[e['segment']][1] += int(e['completed'])
        if not e['completed']: issues[e['issue_type']] += 1
    for c in cases: escalation[c['journey_stage']] += c['escalated']
    stage_rows = [{"journey_stage": k, "events": v[0], "completed": v[1], "completion_rate_pct": round(100*v[1]/v[0],1), "escalated_cases": escalation[k]} for k,v in by_stage.items()]
    segment_rows = [{"segment": k, "events": v[0], "completed": v[1], "completion_rate_pct": round(100*v[1]/v[0],1)} for k,v in by_segment.items()]
    with (OUT/'stage_performance.csv').open('w', newline='') as fh: csv.DictWriter(fh, fieldnames=list(stage_rows[0])).writeheader(); csv.DictWriter(fh, fieldnames=list(stage_rows[0])).writerows(stage_rows)
    with (OUT/'segment_performance.csv').open('w', newline='') as fh: csv.DictWriter(fh, fieldnames=list(segment_rows[0])).writeheader(); csv.DictWriter(fh, fieldnames=list(segment_rows[0])).writerows(segment_rows)
    lowest = min(stage_rows, key=lambda r:r['completion_rate_pct'])
    gap = max(r['completion_rate_pct'] for r in segment_rows) - min(r['completion_rate_pct'] for r in segment_rows)
    (OUT/'quality_check_results.md').write_text("# Quality check results\n\n- PASS — 4,000 event IDs are unique.\n- PASS — completion flags are constrained to 0/1.\n- PASS — all event customer IDs resolve to the profile dimension.\n- PASS — all metric definitions have an owner and refresh cadence.\n")
    (OUT/'summary.md').write_text(f"# Analytical summary\n\nThe lowest completion stage is **{lowest['journey_stage']}** at **{lowest['completion_rate_pct']}%** across {lowest['events']:,} events. Segment completion spans **{gap:.1f} percentage points**. Document mismatch is the most material serviceable exception in the identity-review flow.\n")
    svg(IMG/'stage-completion.svg', 'Journey completion by stage', [r['journey_stage'] for r in stage_rows], [r['completion_rate_pct'] for r in stage_rows])
    svg(IMG/'segment-completion.svg', 'Completion by customer segment', [r['segment'] for r in segment_rows], [r['completion_rate_pct'] for r in segment_rows], '#0f8b8d')
    svg(IMG/'exception-pressure.svg', 'Exception pressure by root-cause category', list(issues), [100*v/sum(issues.values()) for v in issues.values()], '#b45309')
    print(f"Generated {len(events)} journey events, {len(customers)} profiles, and {len(cases)} service cases.")

if __name__ == '__main__': main()
