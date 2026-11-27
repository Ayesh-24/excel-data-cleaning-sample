#!/usr/bin/env python3
"""Generate an Excel data-cleaning BEFORE/AFTER gallery sample (fictional sample data)."""
import csv
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "/home/hatch/workspace/goals/claude-code-ai-agent-fiverr-gig/files"
IMG_PATH = f"{OUT_DIR}/fiverr-excel-before-after-sample.jpg"

before_rows = [
    ["Name", "Email", "Date", "Amount"],
    [" ali raza ", "ALI@EXAMPLE.COM", "01/02/2026", "Rs 1,500"],
    ["Sara Khan", "sara@example.com", "2026-02-03", "1500"],
    ["ali raza", "ali@example.com", "02-01-2026", "1500.00"],
    ["OMAR FAROOQ", "omar@@example.com", "Feb 4 2026", ""],
    ["Sara  Khan", "sara@example.com", "03/02/2026", "Rs.1500"],
]
after_rows = [
    ["Name", "Email", "Date", "Amount"],
    ["Ali Raza", "ali@example.com", "2026-02-01", "1500"],
    ["Omar Farooq", "omar@example.com", "2026-02-04", "-"],
    ["Sara Khan", "sara@example.com", "2026-02-03", "1500"],
]

with open(f"{OUT_DIR}/excel-sample-before.csv", "w", newline="") as f:
    csv.writer(f).writerows(before_rows)
with open(f"{OUT_DIR}/excel-sample-after.csv", "w", newline="") as f:
    csv.writer(f).writerows(after_rows)

W, H = 1280, 769
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

def font(size, bold=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(path, size)

GREEN = (33, 115, 70)
DARK = (30, 30, 30)
GREY = (245, 245, 245)
RED = (180, 40, 40)

d.rectangle([0, 0, W, 92], fill=GREEN)
d.text((40, 28), "EXCEL DATA CLEANING - BEFORE / AFTER", font=font(34, True), fill="white")

def draw_table(x, y, rows, col_w, row_h=44, header_fill=(60, 60, 60)):
    for r, row in enumerate(rows):
        cy = y + r * row_h
        fill = header_fill if r == 0 else (GREY if r % 2 == 0 else "white")
        d.rectangle([x, cy, x + sum(col_w), cy + row_h], fill=fill, outline=(200, 200, 200))
        cx = x
        for c, val in enumerate(row):
            d.text((cx + 8, cy + 12), val, font=font(16, r == 0), fill="white" if r == 0 else DARK)
            cx += col_w[c]
    return y + len(rows) * row_h

d.text((40, 118), "BEFORE (messy)", font=font(26, True), fill=RED)
draw_table(40, 158, before_rows, [140, 195, 130, 95])

d.text((W // 2 - 28, 300), ">>", font=font(48, True), fill=GREEN)

d.text((690, 118), "AFTER (clean)", font=font(26, True), fill=GREEN)
draw_table(690, 158, after_rows, [140, 195, 130, 95], header_fill=GREEN)

notes = [
    "Duplicates removed  -  Dates standardized (YYYY-MM-DD)",
    "Emails fixed & lowercased  -  Amounts made numeric",
    "Extra spaces trimmed  -  Names in proper case",
]
ny = 560
for n in notes:
    d.text((40, ny), "- " + n, font=font(24), fill=DARK)
    ny += 42

d.rectangle([0, H - 56, W, H], fill=(240, 240, 240))
d.text((40, H - 42), "Sample data for demo only - not a real client file", font=font(20), fill=(90, 90, 90))

img.save(IMG_PATH, quality=90)
print("saved", IMG_PATH, img.size)
