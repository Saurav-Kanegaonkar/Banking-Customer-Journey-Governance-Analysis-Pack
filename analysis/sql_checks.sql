-- Portable checks for a governed journey-metrics layer.
SELECT journey_stage, COUNT(*) AS events, AVG(completed) AS completion_rate
FROM journey_events GROUP BY journey_stage;

SELECT COUNT(*) AS orphan_events
FROM journey_events e LEFT JOIN customer_profiles c ON e.customer_id = c.customer_id
WHERE c.customer_id IS NULL;

SELECT metric_name FROM metric_definitions
WHERE owner IS NULL OR refresh IS NULL OR quality_rule IS NULL;

