# AquaWatch — Monitoring and Observability

## 1. Overview

AquaWatch includes a self-hosted monitoring stack running in the local Alpine Linux virtual machine using Docker Compose.

The stack collects host-level and container-level metrics, stores time-series data, and provides dashboards for monitoring system and container performance.

The monitoring stack consists of:

- **Prometheus** — collects and stores metrics.
- **Node Exporter** — exposes host-level system metrics.
- **cAdvisor** — exposes Docker container metrics.
- **Grafana** — connects to Prometheus and visualises collected metrics through dashboards.

This monitoring setup is part of the local AquaWatch environment. It should not be confused with monitoring of the separately hosted Render and Neon production services.

## 2. Monitoring Architecture

The monitoring data flow is:

1. Node Exporter collects metrics from the Alpine VM.
2. cAdvisor collects metrics about running containers.
3. Prometheus scrapes Node Exporter, cAdvisor and its own metrics endpoint.
4. Grafana queries Prometheus and displays the collected metrics in dashboards.

```text
              Alpine Linux VM
             (QEMU Virtual Machine)
                      |
          +-----------+-----------+
          |                       |
          v                       v
    Node Exporter              cAdvisor
    Host metrics             Container metrics
          |                       |
          +-----------+-----------+
                      |
                      v
                 Prometheus
              Metrics collection
               15-second scrape
                 7-day retention
                      |
                      v
                   Grafana
             Dashboards and visualisation
