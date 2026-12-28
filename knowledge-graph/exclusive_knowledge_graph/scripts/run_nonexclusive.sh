#!/bin/bash
# Process every Non-Exclusive ZIP in ~/Downloads. Safe to rerun after adding more ZIPs.
#   ./run_nonexclusive.sh            unpack, fetch YouTube, build dossiers + graph
#   ./run_nonexclusive.sh scrape     also collect Instagram for creators not yet scraped (hours)
set -e
cd "$(dirname "$0")"
export DATASET=nonexclusive
python3 -B nx.py ingest
if [ "$1" = "scrape" ]; then
  python3 -B nx_igqueue.py
  Q="$HOME/Downloads/opraah_data/insta_scraper/data/kg/missing_ig_nx.txt"
  if [ -s "$Q" ]; then
    (cd "$HOME/Downloads/opraah_data/insta_scraper" && caffeinate -i .venv/bin/python -u -m opraah_scraper run \
      --input "$HOME/Downloads/opraah_data/non-exclusive-roster-2026-11-16.csv" --only "$(paste -sd, "$Q")" \
      --detail none --new-run 2>&1 | tee "data/kg/ig_run_nx_$(date +%F_%H%M).log")
  fi
fi
python3 -B yt_fetch.py channels
python3 -B yt_fetch.py videos --no-comments
python3 -B web_links.py
python3 -B build_final.py
python3 -B build_graph.py
