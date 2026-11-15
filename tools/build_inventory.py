#!/usr/bin/env python3
"""Build Aura & Scape inventory workbook (brand-styled, for Antima & Shilpa)."""
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

# Brand palette (from src/styles/global.css)
NAVY   = "FF153552"
GOLD   = "FFD4AF37"
GOLDLT = "FFF3E8C8"
IVORY  = "FFFBF8F3"
BLUSH  = "FFF7EFEF"
MUTED  = "FF6E655F"
BORDER = "FFEAE3D2"
WHITE  = "FFFFFFFF"

F_TITLE  = Font(name="Georgia", size=22, color=NAVY)
F_SUB    = Font(name="Arial", size=10, color=MUTED)
F_HDR    = Font(name="Arial", size=10, bold=True, color=WHITE)
F_SECT   = Font(name="Georgia", size=13, color=NAVY)
F_BODY   = Font(name="Arial", size=10, color="FF1F1F1F")
F_NOTE   = Font(name="Arial", size=9, color=MUTED, italic=True)
F_KPI_N  = Font(name="Georgia", size=16, color=NAVY)
F_KPI_L  = Font(name="Arial", size=9, bold=True, color=MUTED)

FILL_NAVY  = PatternFill("solid", fgColor=NAVY)
FILL_GOLD  = PatternFill("solid", fgColor=GOLD)
FILL_IVORY = PatternFill("solid", fgColor=IVORY)
FILL_BLUSH = PatternFill("solid", fgColor=BLUSH)
FILL_WHITE = PatternFill("solid", fgColor=WHITE)

thin = Side(style="thin", color=BORDER)
B_ALL = Border(left=thin, right=thin, top=thin, bottom=thin)
B_GOLD_BOT = Border(bottom=Side(style="thin", color=GOLD))

GBP = '"£"#,##0.00'
DATEFMT = "DD mmm YYYY"

CATEGORIES = ["Florals & Greenery", "Drapery & Backdrops", "Lighting",
              "Tableware & Tablescapes", "Furniture", "Props & Decor",
              "Signage", "Linen", "Other"]
CONDITIONS = ["Like new", "Good", "Fair", "Needs repair", "Retire"]
STATUS = ["Available", "Booked", "In transit", "Repairs", "Retired"]

wb = Workbook()

def title_block(ws, subtitle, ncols):
    ws["A1"] = "AURA & SCAPE"; ws["A1"].font = F_TITLE
    ws["A1"].fill = FILL_IVORY
    ws["A2"] = subtitle; ws["A2"].font = F_SUB
    for c in range(1, ncols + 1):
        ws.cell(row=1, column=c).fill = FILL_IVORY
        ws.cell(row=2, column=c).fill = FILL_IVORY
        ws.cell(row=3, column=c).fill = FILL_GOLD  # gold rule
    ws.row_dimensions[1].height = 34

def header_row(ws, row, headers, widths):
    for i, (h, w) in enumerate(zip(headers, widths), start=1):
        cell = ws.cell(row=row, column=i, value=h)
        cell.font = F_HDR; cell.fill = FILL_NAVY
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        cell.border = B_ALL
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 24

def data_cell(ws, row, col, value=None, fmt=None, fill=None):
    cell = ws.cell(row=row, column=col)
    if value is not None:
        cell.value = value
    cell.font = F_BODY
    cell.border = B_ALL
    if fmt: cell.number_format = fmt
    if fill: cell.fill = fill
    return cell

# ============================================================ Items
ws = wb.active
ws.title = "Items"
title_block(ws, "Decor inventory — your owned assets, one row per item", 9)
ws["A4"] = None
header_row(ws, 4,
           ["Item №", "Item", "Category", "Qty owned", "Unit cost (£)",
            "Condition", "Status", "Notes", "Total value (£)"],
           [10, 34, 22, 10, 13, 14, 13, 30, 13])
LAST = 500
for r in range(5, LAST + 1):
    fill = FILL_IVORY if r % 2 else None
    for c in range(1, 10):
        data_cell(ws, r, c, fill=fill)
    ws.cell(row=r, column=9).value = f'=IF(OR($D{r}="",$E{r}=""),"",ROUND($D{r}*$E{r},2))'
    ws.cell(row=r, column=9).number_format = GBP
    ws.cell(row=r, column=5).number_format = GBP
    ws.cell(row=r, column=9).font = F_BODY
# example row (realistic — delete when adding your own)
ws["A5"] = "AS-001"; ws["B5"] = "Gold chiavari chairs (set of 10)"
ws["C5"] = "Furniture"; ws["D5"] = 10; ws["E5"] = 18.50
ws["F5"] = "Good"; ws["G5"] = "Available"
ws["H5"] = "Checked before every hire — swivel on #4 wobbles"
ws["A5"].font = Font(name="Arial", size=10, italic=True, color=MUTED)
for c in range(2, 9):
    ws.cell(row=5, column=c).font = Font(name="Arial", size=10, italic=True, color=MUTED)

dv_cat = DataValidation(type="list", formula1='"' + ",".join(CATEGORIES) + '"', allow_blank=True)
dv_con = DataValidation(type="list", formula1='"' + ",".join(CONDITIONS) + '"', allow_blank=True)
dv_st  = DataValidation(type="list", formula1='"' + ",".join(STATUS) + '"', allow_blank=True)
ws.add_data_validation(dv_cat); ws.add_data_validation(dv_con); ws.add_data_validation(dv_st)
dv_cat.add(f"C5:C{LAST}"); dv_con.add(f"F5:F{LAST}"); dv_st.add(f"G5:G{LAST}")
dn = DefinedName("ItemsList", attr_text=f"'Items'!$B$5:$B${LAST}")
wb.defined_names.add(dn)
ws.auto_filter.ref = f"A4:I{LAST}"
ws.freeze_panes = "A5"
ws.sheet_view.showGridLines = False

# ============================================================ Event Log
ws2 = wb.create_sheet("Event Log")
title_block(ws2, "Hire log — what went out to which event, and when it came back", 9)
header_row(ws2, 4,
           ["Date out", "Event", "Client", "Item", "Qty", "Date returned",
            "Condition on return", "Status", "Notes"],
           [13, 26, 18, 32, 8, 15, 17, 12, 26])
for r in range(5, LAST + 1):
    fill = FILL_IVORY if r % 2 else None
    for c in range(1, 10):
        data_cell(ws2, r, c, fill=fill)
    ws2.cell(row=r, column=8).value = f'=IF($A{r}="","",IF($F{r}="","Out","Returned"))'
    for c in (1, 6):
        ws2.cell(row=r, column=c).number_format = DATEFMT
# example row
ws2["A5"] = date(2026, 2, 14); ws2["B5"] = "Bella & James wedding"
ws2["C5"] = "Bella & James"; ws2["D5"] = "Gold chiavari chairs (set of 10)"
ws2["E5"] = 10; ws2["F5"] = date(2026, 2, 16); ws2["G5"] = "Good"
ws2["H5"] = '=IF($A5="","",IF($F5="","Out","Returned"))'
ws2["I5"] = "All chairs back, same condition"
for c in range(1, 10):
    ws2.cell(row=5, column=c).font = Font(name="Arial", size=10, italic=True, color=MUTED)

dv_item = DataValidation(type="list", formula1="ItemsList", allow_blank=True)
dv_con2 = DataValidation(type="list", formula1='"' + ",".join(CONDITIONS) + '"', allow_blank=True)
ws2.add_data_validation(dv_item); ws2.add_data_validation(dv_con2)
dv_item.add(f"D5:D{LAST}"); dv_con2.add(f"G5:G{LAST}")
ws2.auto_filter.ref = f"A4:I{LAST}"
ws2.freeze_panes = "A5"
ws2.sheet_view.showGridLines = False

# ============================================================ Summary
ws3 = wb.create_sheet("Summary")
title_block(ws3, "Live totals — these update themselves, don't edit this sheet", 7)
for c in range(1, 8):
    ws3.column_dimensions[get_column_letter(c)].width = 20
ws3["A5"] = "At a glance"; ws3["A5"].font = F_SECT
kpis = [
    ("Items in catalogue", f"=COUNTA(Items!$B$5:$B${LAST})", None),
    ("Units owned", f"=SUM(Items!$D$5:$D${LAST})", "0"),
    ("Value of inventory", f"=SUM(Items!$I$5:$I${LAST})", GBP),
    ("Units out right now",
     f"=SUMPRODUCT(('Event Log'!$A$5:$A${LAST}<>\"\")*('Event Log'!$F$5:$F${LAST}=\"\")*('Event Log'!$E$5:$E${LAST}))", "0"),
    ("Events logged", f"=COUNTA('Event Log'!$B$5:$B${LAST})", "0"),
]
r = 6
for label, formula, fmt in kpis:
    ws3.cell(row=r, column=1, value=label).font = F_KPI_L
    cell = ws3.cell(row=r, column=2, value=formula)
    cell.font = F_KPI_N
    cell.fill = FILL_BLUSH; cell.border = B_ALL
    if fmt: cell.number_format = fmt
    r += 1

r += 1
ws3.cell(row=r, column=1, value="By category").font = F_SECT
r += 1
hdr = r
for i, h in enumerate(["Category", "Items", "Units", "Value"]):
    cell = ws3.cell(row=r, column=1 + i, value=h)
    cell.font = F_HDR; cell.fill = FILL_NAVY; cell.border = B_ALL
r += 1
first_cat = r
for cat in CATEGORIES:
    ws3.cell(row=r, column=1, value=cat).font = F_BODY
    ws3.cell(row=r, column=2, value=f"=COUNTIF(Items!$C$5:$C${LAST},$A{r})").font = F_BODY
    ws3.cell(row=r, column=3, value=f"=SUMIF(Items!$C$5:$C${LAST},$A{r},Items!$D$5:$D${LAST})").font = F_BODY
    ws3.cell(row=r, column=4, value=f"=SUMIF(Items!$C$5:$C${LAST},$A{r},Items!$I$5:$I${LAST})").number_format = GBP
    ws3.cell(row=r, column=4).font = F_BODY
    for c in range(1, 5):
        ws3.cell(row=r, column=c).border = B_ALL
        if r % 2: ws3.cell(row=r, column=c).fill = FILL_IVORY
    r += 1
last_cat = r - 1
for c, val in [(1, "Total"), (2, f"=SUM(B{first_cat}:B{last_cat})"),
               (3, f"=SUM(C{first_cat}:C{last_cat})"),
               (4, f"=SUM(D{first_cat}:D{last_cat})")]:
    cell = ws3.cell(row=r, column=c, value=val)
    cell.font = Font(name="Arial", size=10, bold=True, color=NAVY)
    cell.border = B_ALL
    if c == 4: cell.number_format = GBP

r += 2
ws3.cell(row=r, column=1, value="Where to type").font = F_SECT
legend = [
    ("Items", "Every row 5 and below — add a new asset each row"),
    ("Event Log", "Every row 5 and below — log each hire out and its return"),
    ("Summary", "Nothing — it calculates itself"),
]
r += 1
for sheet, what in legend:
    ws3.cell(row=r, column=1, value=sheet).font = F_BODY
    ws3.cell(row=r, column=2, value=what).font = F_BODY
    ws3.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
    r += 1
r += 1
ws3.cell(row=r, column=1,
         value="Tip: the italic row on each sheet is an example — replace it with your own data. "
               "Category, condition and status pick from the dropdowns.").font = F_NOTE
ws3.sheet_view.showGridLines = False

# order: Overview info lives on Summary; put Summary first for a friendly landing
wb.move_sheet("Summary", offset=-2)

# Overview tab: keep it as "Start here"
ws4 = wb.create_sheet("Start Here", 0)
title_block(ws4, "Shared inventory workbook — keep this tab handy", 6)
for c in range(1, 7):
    ws4.column_dimensions[get_column_letter(c)].width = 22
ws4.column_dimensions["A"].width = 4
ws4.column_dimensions["B"].width = 26
ws4.column_dimensions["C"].width = 60
rows = [
    ("What this is", "A shared list of everything Aura & Scape owns for events — and a log of what goes out to each event and comes back."),
    ("Items", "Your catalogue. One row per asset: chair set, drapery kit, lighting rig, floral arch… with quantity, cost and condition. Status dropdown: Available / Booked / In transit / Repairs / Retired."),
    ("Event Log", "The hire diary. Date out, event, client, item, quantity, date returned, condition on return. Status (Out / Returned) calculates itself."),
    ("Summary", "Live totals — item count, inventory value in £, units currently out, breakdown by category. Do not edit it."),
]
r = 5
ws4.cell(row=r, column=2, value="Sheet").font = F_HDR
ws4.cell(row=r, column=2).fill = FILL_NAVY
ws4.cell(row=r, column=3, value="What to do there").font = F_HDR
ws4.cell(row=r, column=3).fill = FILL_NAVY
ws4.merge_cells(start_row=r, start_column=3, end_row=r, end_column=6)
r += 1
for sheet, what in rows:
    ws4.cell(row=r, column=2, value=sheet).font = Font(name="Arial", size=10, bold=True, color=NAVY)
    ws4.cell(row=r, column=3, value=what).font = F_BODY
    ws4.cell(row=r, column=3).alignment = Alignment(wrap_text=True, vertical="top")
    ws4.merge_cells(start_row=r, start_column=3, end_row=r, end_column=6)
    for c in range(2, 7):
        ws4.cell(row=r, column=c).border = B_ALL
    ws4.row_dimensions[r].height = 30
    r += 1
r += 1
notes = [
    "Only type inside the tables (row 5 and below). Leave the navy header row as it is.",
    "The italic row on each data sheet is an example — replace it with real data.",
    "Share this file on Google Drive / OneDrive and give both of you edit access — that keeps it truly shared.",
]
for n in notes:
    ws4.cell(row=r, column=2, value="•  " + n).font = F_NOTE
    ws4.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
    r += 1
r += 1
ws4.cell(row=r, column=2, value="Aura & Scape  •  hello@auranscape.co.uk  •  Where Memories Become Magic").font = F_NOTE

wb.save("inventory.xlsx")
print("saved inventory.xlsx")
