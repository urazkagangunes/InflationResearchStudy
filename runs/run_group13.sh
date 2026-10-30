#!/bin/bash
# run_group13.sh — Runs all TÜİK Group 13 (Personal Care, Cosmetics & Services) scrapers sequentially
# Cron: 0 3 * * * /home/onurkaandemirtas/InflationResearchStudy/runs/run_group13.sh >> /home/onurkaandemirtas/InflationResearchStudy/logs/group13/cron.log 2>&1

BASE="$(cd "$(dirname "$0")/.." && pwd)"
COSMETICS_DIR="$BASE/InflationItems/Codes/13_Personal_Care/Cosmetics"
DATE=$(date +%Y-%m-%d)
LOG_DIR="$BASE/logs/group13"
mkdir -p "$LOG_DIR"

echo ""
echo "========================================"
echo "  TÜİK Group 13 Scraping Run: $DATE"
echo "========================================"

# Python environment — activate venv if present
if [ -f "$BASE/.venv/bin/activate" ]; then
    source "$BASE/.venv/bin/activate"
    echo "[venv] Activated."
fi

# --- Scraper runner function ---
run_scraper() {
    local name="$1"
    local script="$2"
    local workdir="$3"
    local timeout_secs="${4:-7200}"
    local log="$LOG_DIR/${name}_${DATE}.log"

    echo ""
    echo "--- Starting: $name ---"
    if [ ! -f "$script" ]; then
        echo "[$name] SKIPPED — script not found: $script"
        return
    fi

    pushd "$workdir" > /dev/null
    timeout "$timeout_secs" python3 -u "$script" > "$log" 2>&1
    local exit_code=$?
    popd > /dev/null

    if [ $exit_code -eq 124 ]; then
        echo "[$name] ⏱ TIMEOUT (${timeout_secs}s exceeded) — log: $log"
    elif [ $exit_code -eq 0 ]; then
        echo "[$name] ✓ SUCCESS"
    else
        echo "[$name] ✗ ERROR (exit code: $exit_code) — log: $log"
        tail -5 "$log" | sed 's/^/    /'
    fi
}

# =============================================
# COSMETICS SCRAPERS (14 Retailers)
# =============================================

run_scraper "Avon" \
    "$COSMETICS_DIR/Avon/avon.py" \
    "$COSMETICS_DIR/Avon"

run_scraper "BeymenBeauty" \
    "$COSMETICS_DIR/Beymen Beauty/beymen_scraper.py" \
    "$COSMETICS_DIR/Beymen Beauty"

# Boyner is paused due to Cloudflare Turnstile datacenter challenge
# run_scraper "Boyner" \
#     "$COSMETICS_DIR/Boyner/run_all_boyner.py" \
#     "$COSMETICS_DIR/Boyner"

run_scraper "Dermoeczanem" \
    "$COSMETICS_DIR/Dermoeczanem/dermoeczanem_scraper.py" \
    "$COSMETICS_DIR/Dermoeczanem"

run_scraper "Kozmela" \
    "$COSMETICS_DIR/Kozmela/kozmela_scraper.py" \
    "$COSMETICS_DIR/Kozmela"

run_scraper "Eveshop" \
    "$COSMETICS_DIR/Eveshop/eveshop_scraper.py" \
    "$COSMETICS_DIR/Eveshop"

run_scraper "Flormar" \
    "$COSMETICS_DIR/Flormar/flormar_scraper.py" \
    "$COSMETICS_DIR/Flormar"

run_scraper "Gratis" \
    "$COSMETICS_DIR/Gratis/gratis_scraper.py" \
    "$COSMETICS_DIR/Gratis" \
    12600

run_scraper "Dermomarket" \
    "$COSMETICS_DIR/Dermomarket/dermomarket_scraper.py" \
    "$COSMETICS_DIR/Dermomarket"

run_scraper "GoldenRose" \
    "$COSMETICS_DIR/GoldenRose/scripts/run_scraper.py" \
    "$COSMETICS_DIR/GoldenRose"

run_scraper "LOccitane" \
    "$COSMETICS_DIR/Loccitane/loccitane_scraper.py" \
    "$COSMETICS_DIR/Loccitane"

run_scraper "MandS" \
    "$COSMETICS_DIR/M&S/m&s.py" \
    "$COSMETICS_DIR/M&S"

run_scraper "Pazarium" \
    "$COSMETICS_DIR/Pazarium/pazarium_scraper.py" \
    "$COSMETICS_DIR/Pazarium"

run_scraper "Rossmann" \
    "$COSMETICS_DIR/Rossmann/scripts/main.py" \
    "$COSMETICS_DIR/Rossmann"

run_scraper "Watsons" \
    "$COSMETICS_DIR/Watsons/watsons_scraper.py" \
    "$COSMETICS_DIR/Watsons"

# =============================================
# PERSONAL EFFECTS SCRAPERS (CivilBaby, Derimod, Bagmori, AtasunOptik)
# =============================================
PE_DIR="$BASE/InflationItems/Codes/13_Personal_Care/PersonalEffects"

run_scraper "CivilBaby" \
    "$PE_DIR/CivilBaby/civil_baby_scraper.py" \
    "$PE_DIR/CivilBaby"

run_scraper "Derimod" \
    "$PE_DIR/Derimod/derimod_scraper.py" \
    "$PE_DIR/Derimod"

run_scraper "Bagmori" \
    "$PE_DIR/Bagmori/bagmori_scraper.py" \
    "$PE_DIR/Bagmori"

run_scraper "AtasunOptik" \
    "$PE_DIR/AtasunOptik/atasun_scraper.py" \
    "$PE_DIR/AtasunOptik"

# =============================================
# GROUP 13 SERVICES, JEWELLERY & DAYCARE SCRAPERS
# =============================================
run_scraper "DiyanetHac" \
    "$BASE/InflationItems/Codes/13_Personal_Care/Services/DiyanetHac/diyanet_hac_scraper.py" \
    "$BASE/InflationItems/Codes/13_Personal_Care/Services/DiyanetHac"

echo ""
echo "--- Group 13 Services, Jewellery & Daycare Scrapers ---"
python3 -u "$BASE/InflationItems/Codes/13_Personal_Care/PersonalCareServices/run_all_group13_scrapers.py" --services-only 2>&1 || true

# =============================================
# COICOP STANDARDIZATION (product_name, price, category_number, sub_category_number)
# =============================================
echo ""
echo "--- Standardizing Group 13 Headers to TÜİK COICOP Schema ---"
python3 "$BASE/InflationItems/Codes/13_Personal_Care/standardize_group13_headers.py" "$DATE" 2>&1 || true

# =============================================
# INFLATION CALCULATION
# =============================================
echo ""
echo "--- Cosmetics Inflation Calculation ---"
python3 "$BASE/Inflations/Codes/13_Personal_Care/Cosmetics/cosmetics_inflation.py" --date "$DATE" 2>&1 || true

echo ""
echo "--- TÜİK Group 13 Unified Inflation Calculation ---"
python3 "$BASE/Inflations/Codes/13_Personal_Care/PersonalCareServices/group13_inflation.py" --date "$DATE" 2>&1 || true

# =============================================
# GIT PUSH
# =============================================
echo ""
echo "--- Git push ---"
cd "$BASE"
git pull --rebase origin master 2>&1 || true
git add InflationItems/Datas/13_Personal_Care/ \
        Inflations/Datas/13_Personal_Care/ 2>/dev/null || true

if git diff --cached --quiet; then
    echo "No new data to commit. Skipping push."
else
    git commit -m "daily group 13 scrape and inflation $DATE"
    git push origin master 2>&1 || git push
    echo "Git push: ✓ SUCCESS"
fi

# =============================================
# DATA RETENTION CLEANUP
# =============================================
# Data purge disabled: CSV data files are retained permanently on server.
# DATAS_COSMETICS="$BASE/InflationItems/Datas/13_Personal_Care/Cosmetics"
# if [ -d "$DATAS_COSMETICS" ]; then
#     find "$DATAS_COSMETICS" -type f -name "*.csv" -mtime +2 -exec rm -f {} +
# fi

# Remove old execution log files (keep 7 days of logs)
if [ -d "$LOG_DIR" ]; then
    find "$LOG_DIR" -type f -name "*.log" -mtime +7 -exec rm -f {} +
fi

echo ""
echo "========================================"
echo "  Finished: $DATE"
echo "========================================"
