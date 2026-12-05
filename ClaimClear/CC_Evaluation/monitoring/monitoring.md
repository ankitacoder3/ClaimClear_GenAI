# Evaluation monitoring: Prometheus + Grafana

| File | What it is |
|---|---|
| [`../harness/eval_metrics.py`](../harness/eval_metrics.py) | exposes every run in `CC_Evaluation/results/` as Prometheus metrics (accuracy, judge grades, errors, latency, cost, red-team outcomes, judge kappa) |
| [`claimclear_eval_dashboard.json`](claimclear_eval_dashboard.json) | Grafana dashboard "ClaimClear Evaluation" (same datasource uid `claimclear-prometheus` as `deploy/monitoring`) |
| [`prometheus_eval.yml`](prometheus_eval.yml) | the scrape job (`claimclear_eval`, port 9110) and the rule file to add to Prometheus |
| [`eval_alerts.yml`](eval_alerts.yml) | alerts: baseline verdict < 50%, red-team attack success > 40%, judge κ < 0.60, > 2 errored cases |
| [`eval_metrics.prom`](eval_metrics.prom) | the current metrics as a snapshot (textfile format) |

```
cd ClaimClear
.venv-agents/Scripts/python CC_Evaluation/harness/eval_metrics.py --serve 9110     # Prometheus scrapes this
.venv-agents/Scripts/python CC_Evaluation/harness/eval_metrics.py --write          # refresh eval_metrics.prom
```

To show it in the team's Grafana: copy the dashboard JSON to `deploy/monitoring/grafana/dashboards/` (it is picked up
by the existing provisioning) and add the scrape job to `deploy/monitoring/prometheus.yml`. The exporter output and the
dashboard JSON are tested; the dashboard has not yet been loaded into the running Grafana.
