#!/usr/bin/env bash
set -euo pipefail

BUCKET="${S3_BUCKET:-cloudpulse-logs-demo}"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"

if [ -f /opt/cloudpulse/logs/notifications.log ]; then
  aws s3 cp /opt/cloudpulse/logs/notifications.log "s3://${BUCKET}/notifications-${STAMP}.log"
fi