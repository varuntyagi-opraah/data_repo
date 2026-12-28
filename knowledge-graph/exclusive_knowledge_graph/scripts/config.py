"""Which creator set the pipeline works on. DATASET=nonexclusive switches every script;
the default is the Exclusive set."""
import os
from datetime import date

DOWN = os.path.expanduser("~/Downloads")
SCRIPTS = os.path.dirname(os.path.abspath(__file__))
NX = os.environ.get("DATASET", "exclusive") == "nonexclusive"
_EX = os.path.join(DOWN, "opraah_data", "exclusive-roster-2026-11-16.csv")
_NE = os.path.join(DOWN, "opraah_data", "non-exclusive-roster-2026-11-16.csv")
ROOT = os.path.join(DOWN, "nonexclusive_knowledge_graph" if NX else "exclusive_knowledge_graph")
ROSTER = _NE if NX else _EX
OTHER_ROSTER = _EX if NX else _NE
OTHER_LABEL = "Exclusive roster" if NX else "Non-Exclusive / Agency roster"
SET_LABEL = "Non-Exclusive / Agency" if NX else "Exclusive"
if os.environ.get("DATASET") == "superexclusive":
    ROOT, SET_LABEL = os.path.join(DOWN, "superexclusive_knowledge_graph"), "Super Exclusive"
KEYFILE = os.path.join(DOWN, "opraah_data", "yt_api.txt")
QUOTA_DIR = os.path.join(DOWN, "exclusive_knowledge_graph", "youtube_data")  # one key, one shared counter
TODAY = date.today().isoformat() if NX else "2026-11-30"          # date shown on generated facts
ERA = "30 Nov - 1 Dec 2026" if NX else "26-30 Nov 2026"           # when the earlier dossiers were written
