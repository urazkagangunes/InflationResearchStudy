#!/bin/bash
# run_group3.sh — Master execution runner for TÜİK Group 03 (Clothing & Footwear) scrapers
# Aligned with TÜİK COICOP 2026 standards.
#
# Usage:
#   ./runs/run_group3.sh                # Run all 18 store scrapers (2 workers parallel)
#   ./runs/run_group3.sh Zara Civil     # Run specific store scrapers only
#   ./runs/run_group3.sh --workers 4    # Run with 4 parallel worker threads
#   ./runs/run_group3.sh --list         # List all 18 configured scrapers
#
# Cron example (daily at 00:00):
#   0 0 * * * /home/onurkaandemirtas/InflationResearchStudy/runs/run_group3.sh >> /home/onurkaandemirtas/InflationResearchStudy/logs/group03_cron.log 2>&1

set -e

# Resolve repository root
BASE="$(cd "$(dirname "$0")/.." && pwd)"
DATE=$(date +%Y-%m-%d)
LOG_DIR="$BASE/logs/$DATE"
mkdir -p "$LOG_DIR"

echo "======================================================================"
echo "  TÜİK Group 03 (Clothing & Footwear) Scraping Run: $DATE"
echo "======================================================================"

# Activate Python virtual environment if available
if [ -f "$BASE/venv/bin/activate" ]; then
    source "$BASE/venv/bin/activate"
    echo "[venv] Activated: $BASE/venv"
elif [ -f "$BASE/.venv/bin/activate" ]; then
    source "$BASE/.venv/bin/activate"
    echo "[venv] Activated: $BASE/.venv"
fi

# Ensure output buffering doesn't delay logs
export PYTHONUNBUFFERED=1
export PYTHONIOENCODING=utf-8

# Execute the parallel Python runner
exec python3 -u "$BASE/runs/run_group3.py" "$@"
