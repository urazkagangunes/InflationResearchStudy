#!/bin/bash
# run_group10.sh — Master execution runner for TÜİK Group 10 (Education Services)
# Aligned with TÜİK COICOP 2026 standards.
#
# Cron on server (185.254.28.210):
#   0 3 * * * /home/onurkaandemirtas/InflationResearchStudy/runs/run_group10.sh >> /home/onurkaandemirtas/InflationResearchStudy/logs/group10_cron.log 2>&1

set -e

BASE="$(cd "$(dirname "$0")/.." && pwd)"
DATE=$(date +%Y-%m-%d)
LOG_DIR="$BASE/logs/group10"
mkdir -p "$LOG_DIR"

echo ""
echo "======================================================================"
echo "  TÜİK Group 10 (Education Services) Scraping Run: $DATE"
echo "======================================================================"

# Git pull latest changes from master
cd "$BASE"
echo "[git] Pulling latest changes from master..."
git pull origin master 2>&1 || true

# Activate Python virtual environment if available
if [ -f "$BASE/.venv/bin/activate" ]; then
    source "$BASE/.venv/bin/activate"
    echo "[venv] Activated: $BASE/.venv"
elif [ -f "$BASE/venv/bin/activate" ]; then
    source "$BASE/venv/bin/activate"
    echo "[venv] Activated: $BASE/venv"
fi

export PYTHONUNBUFFERED=1
export PYTHONIOENCODING=utf-8

# Run parallel scrapers, standardization and inflation calculation
echo "[runner] Starting Category 10 execution..."
python3 -u "$BASE/runs/run_group10.py" "$@" || true

# Run Category 10 inflation calculation explicitly if not already run
INFLATION_SCRIPT="$BASE/Inflations/Codes/10_Education/group10_inflation.py"
if [ -f "$INFLATION_SCRIPT" ]; then
    echo "[inflation] Running Category 10 Inflation Calculation..."
    python3 -u "$INFLATION_SCRIPT" --date "$DATE" || true
fi

# Data saved locally in InflationItems/Datas/10_Education/ (Manual push by user)
echo ""
echo "[data] Scraped CSVs saved in $BASE/InflationItems/Datas/10_Education/"

# Rotate old execution logs (keep last 7 days)
if [ -d "$LOG_DIR" ]; then
    find "$LOG_DIR" -type f -name "*.log" -mtime +7 -exec rm -f {} +
fi

echo ""
echo "======================================================================"
echo "  Finished Category 10 Run: $DATE"
echo "======================================================================"
