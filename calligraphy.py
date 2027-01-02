#Note: first draft written with assistance from Google's AI
#      further development assisted by Claude

import math
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
import argparse

def positive_float(text):
    value = float(text)
    if value <= 0:
        raise argparse.ArgumentTypeError("must be greater than 0")
    return value

def slant_angle(text):
    value = float(text)
    if not 10 <= value <= 89:
        raise argparse.ArgumentTypeError("must be between 10 and 89 degrees")
    return value

parser = argparse.ArgumentParser()
parser.add_argument('filename', nargs='?', default='calligraphy_practice.pdf')
parser.add_argument('-x', '--xheight', default=6.0, type=positive_float)
parser.add_argument('-a', '--ascender', default=1.5, type=positive_float)
parser.add_argument('-d', '--descender', default=1.5, type=positive_float)
parser.add_argument('-s', '--slant', default=55.0, type=slant_angle)

args = parser.parse_args()

filename = args.filename
x_height_mm = args.xheight
ascender_ratio = args.ascender
descender_ratio = args.descender
slant_angle_deg = args.slant
row_gap_mm = 8.0
margin_mm = 15.0

c = canvas.Canvas(filename, pagesize=letter)
page_width, page_height = letter

# Convert measurements to points
margin = margin_mm * mm
x_h = x_height_mm * mm
asc_h = x_h * ascender_ratio
desc_h = x_h * descender_ratio
row_gap = row_gap_mm * mm
total_row_height = asc_h + x_h + desc_h

if total_row_height > page_height - 2 * margin:
    parser.error("one row is taller than the page; reduce the x-height or the ascender/descender ratios")

# Start drawing from the top margin downwards
current_y = page_height - margin

while current_y - total_row_height >= margin:
    y_ascender = current_y
    y_waistline = current_y - asc_h
    y_baseline = y_waistline - x_h
    y_descender = y_baseline - desc_h

    # 1. Draw Slant Lines first (so they sit behind horizontal lines)
    c.setStrokeColorRGB(0.85, 0.85, 0.85)  # Light gray
    c.setLineWidth(0.4)
    c.setDash([])  # Solid line

    # Calculate horizontal offset for the slant angle
    angle_rad = math.radians(slant_angle_deg)
    dx = total_row_height / math.tan(angle_rad)

    slant_spacing = 10 * mm
    x_start = margin - dx
    while x_start < page_width - margin:
        x1, y1 = x_start, y_descender
        x2, y2 = x_start + dx, y_ascender

        # Clip lines to left and right margins
        if x1 < margin:
            y1 += (margin - x1) * math.tan(angle_rad)
            x1 = margin
        if x2 > page_width - margin:
            y2 -= (x2 - (page_width - margin)) * math.tan(angle_rad)
            x2 = page_width - margin

        if x1 < x2:
            c.line(x1, y1, x2, y2)
        x_start += slant_spacing

    # 2. Draw Ascender & Descender Lines (Dashed light gray)
    c.setStrokeColorRGB(0.65, 0.65, 0.65)
    c.setLineWidth(0.5)
    c.setDash(3, 3)
    c.line(margin, y_ascender, page_width - margin, y_ascender)
    c.line(margin, y_descender, page_width - margin, y_descender)

    # 3. Draw Waistline (Solid medium gray)
    c.setStrokeColorRGB(0.5, 0.5, 0.5)
    c.setLineWidth(0.6)
    c.setDash([])
    c.line(margin, y_waistline, page_width - margin, y_waistline)

    # 4. Draw Baseline (Solid dark gray/black for strong visual anchor)
    c.setStrokeColorRGB(0.2, 0.2, 0.2)
    c.setLineWidth(0.9)
    c.line(margin, y_baseline, page_width - margin, y_baseline)

    # Move down to the next row
    current_y = y_descender - row_gap

c.save()
print(f"Saved: {filename}")
