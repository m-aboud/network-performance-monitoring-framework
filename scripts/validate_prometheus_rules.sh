#!/usr/bin/env bash
set -euo pipefail

if ! command -v promtool >/dev/null 2>&1; then
  echo "promtool is not installed; skipping rule validation"
  exit 0
fi

promtool check config monitoring/prometheus/prometheus.yml
promtool check rules monitoring/prometheus/alert_rules.yml
