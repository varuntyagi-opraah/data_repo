"""Builds opraah_data/2026_OP_Wrapped_FINAL.xlsx (tabs Instagram, YouTube, Column guide) from the three FINAL CSVs. Run with plain python3 (needs openpyxl), after wrapped_final.py."""
import csv, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

D = "/Users/varuntyagi/Downloads/opraah_data/"
OUT = D + "2026_OP_Wrapped_FINAL.xlsx"
NUM = re.compile(r"-?\d+(?:\.\d+)?$")
NUMERIC = {"IG followers", "YT subscribers", "Agreement year", "ig_followers_now", "ig_total_posts", "ig_reels_2026_with_views",
           "ig_views_2026", "ig_best_month_views", "ig_top_reel_views", "yt_subscribers_now", "yt_years_on_platform",
           "yt_uploads_2026", "yt_shorts_2026", "yt_views_2026", "yt_best_month_views", "yt_top_video_views",
           "total_views_2026", "best_month_2026_views", "disclosed_brand_posts_2026", "fav_brand_posts", "fav_brand_views"}
WIDE = {"disclosed_brand_posts_detail": 60, "best_brand_by_month": 60, "highlights": 60, "web_highlights": 60,
        "web_highlight_sources": 40, "disclosed_brands_2026": 45, "what it means": 90, "source": 45}
HEAD_FILL = PatternFill("solid", fgColor="111111")
NEW_FILL = PatternFill("solid", fgColor="FF6A00")

wb = Workbook()
wb.remove(wb.active)
for name, f in (("Instagram", "2026_OP_Wrapped_FINAL_Instagram.csv"), ("YouTube", "2026_OP_Wrapped_FINAL_YouTube.csv"),
                ("Column guide", "2026_OP_Wrapped_FINAL_column_guide.csv")):
    rows = list(csv.reader(open(D + f, encoding="utf-8-sig")))
    ws = wb.create_sheet(name)
    head = rows[0]
    first_new = next((i for i, h in enumerate(head) if h == "ig_handle" or h == "yt_channel"), len(head)) if name != "Column guide" else len(head)
    for r in rows:
        ws.append(r)
    for j, h in enumerate(head, 1):
        c = ws.cell(1, j)
        c.font = Font(name="Arial", bold=True, color="FFFFFF")
        c.fill = NEW_FILL if j - 1 >= first_new else HEAD_FILL       # orange = columns added for Wrapped
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.column_dimensions[get_column_letter(j)].width = WIDE.get(h, 22 if j - 1 >= first_new else 18)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            h = head[c.column - 1]
            v = c.value
            if h in NUMERIC and isinstance(v, str) and NUM.match(v):
                c.value = float(v) if "." in v and h == "yt_years_on_platform" else int(float(v))
                c.number_format = "0.0" if h == "yt_years_on_platform" else "#,##0"
            elif v == "":
                c.value = None
            elif isinstance(v, str) and v.startswith("http") and " " not in v:
                c.hyperlink = v
                c.font = Font(name="Arial", color="0563C1", underline="single")
                continue
            c.font = Font(name="Arial")
            if h in WIDE:
                c.alignment = Alignment(wrap_text=False, vertical="top")
    ws.freeze_panes = "B2" if name != "Column guide" else "A2"
    ws.auto_filter.ref = ws.dimensions
    print(name, ws.max_row - 1, "rows x", ws.max_column, "columns")
g = wb["Column guide"]
g.append([])
g.append(["Header colours: black = original sheet column, orange = column added for Wrapped (11 Dec 2026)."])
g.cell(g.max_row, 1).font = Font(name="Arial", italic=True)
wb.save(OUT)
print("saved", OUT)
