import sys
from pathlib import Path
import fitz  # PyMuPDF

# Prompt for target PDF path
target_input = input("Enter path to the target PDF [default: input.pdf]: ").strip()
target_path = Path(target_input) if target_input else Path("input.pdf")

if not target_path.exists():
    print(f"Error: File '{target_path}' not found.")
    sys.exit(1)

# Prompt for margin width in inches
margin_input = input("Enter margin width in inches [default: 1.0]: ").strip()
try:
    margin_inches = float(margin_input) if margin_input else 1.0
except ValueError:
    print("Invalid input. Using default margin of 1.0 inch.")
    margin_inches = 1.0

# 72 points = 1 inch
margin_points = margin_inches * 72

# Open target book
doc = fitz.open(target_path)

for page in doc:
    width = page.rect.width
    height = page.rect.height
    
    left_margin = margin_points
    right_margin = width - margin_points
    
    # Draw Left Line (Red color, 1pt thickness)
    page.draw_line((left_margin, 0), (left_margin, height), color=(1, 0, 0), width=1)
    
    # Draw Right Line
    page.draw_line((right_margin, 0), (right_margin, height), color=(1, 0, 0), width=1)

# Save the new speed-reading ready PDF to the same directory
output_path = target_path.with_name(f"speed_read_{target_path.name}")
doc.save(output_path)
print(f"Successfully saved speed-reading ready PDF to: {output_path}")