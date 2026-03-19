# Cloud Monitoring Internship

## Overview
This project implements a cloud observability system using Prometheus and Grafana.

## Components
- Prometheus (metrics collection)
- Grafana (visualization)
- Node Exporter (infrastructure metrics)
- cAdvisor (container metrics)
- Flask app (application metrics)
- Cost analysis (Python)

## Dashboard Sections
- Infrastructure (CPU, Memory, Disk)
- Applications (Request Rate, Latency)
- Containers (CPU, Memory)
- Cost Analytics (Estimated Cost, Cost per Request, Cost per Service)

## Files
- docker-compose.yml
- prometheus.yml
- app.py
- cost_analysis.py

## Notes
- Error rate not implemented (no error endpoint)
- Latency measured using Prometheus Histogram
- Cost per service simulated using Gauge metrics
