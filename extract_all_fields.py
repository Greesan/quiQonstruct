#!/usr/bin/env python3
"""
Pure JSON extraction of all PDF form field metadata (no PDF modification).
"""

import fitz
import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional


def extract_all_field_metadata(pdf_path: str, json_dir: str = "json_extracted") -> str:
    """
    Extract complete metadata for all PDF form fields to JSON.

    Args:
        pdf_path: Path to the input PDF file
        json_dir: Directory to save JSON files

    Returns:
        Path to the created JSON file
    """
    # Create JSON directory if it doesn't exist
    Path(json_dir).mkdir(exist_ok=True)

    # Dictionary to store all field data by page
    all_fields_by_page = {}

    # Open the PDF (read-only)
    doc = fitz.open(pdf_path)

    for page_num in range(len(doc)):
        page = doc[page_num]
        widgets = page.widgets()

        if widgets:  # Only add page if it has fields
            page_key = f"page_{page_num + 1}"
            all_fields_by_page[page_key] = {}

            for widget in widgets:
                # Extract all metadata for this field
                field_data = {
                    "field_name": widget.field_name,
                    "field_type_string": widget.field_type_string,
                    "field_value": widget.field_value,
                    "text_maxlen": getattr(widget, 'text_maxlen', None),
                    "button_caption": getattr(widget, 'button_caption', ''),
                    "is_required": widget.field_flags & 2 != 0,
                    "is_readonly": widget.field_flags & 1 != 0,
                    "multiline": widget.field_flags & 4096 != 0,
                    "password": widget.field_flags & 8192 != 0,
                    "rect": list(widget.rect),  # [x0, y0, x1, y1]
                }

                # Add choice-specific data for dropdowns/listboxes
                if widget.field_type in [fitz.PDF_WIDGET_TYPE_LISTBOX, fitz.PDF_WIDGET_TYPE_COMBOBOX]:
                    if hasattr(widget, 'choice_values') and widget.choice_values:
                        field_data["choice_values"] = widget.choice_values
                    else:
                        field_data["choice_values"] = []

                # Use field name as key
                all_fields_by_page[page_key][widget.field_name] = field_data

    doc.close()

    # Generate output filename
    input_filename = Path(pdf_path).stem
    json_path = Path(json_dir) / f"{input_filename}.json"

    # Save JSON file
    with open(json_path, 'w') as f:
        json.dump(all_fields_by_page, f, indent=2)

    return str(json_path)


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python extract_all_fields.py <pdf_file>")
        sys.exit(1)

    pdf_file = sys.argv[1]

    try:
        json_file = extract_all_field_metadata(pdf_file)
        print(f"✓ Extracted all field metadata to: {json_file}")

    except Exception as e:
        print(f"Error processing PDF: {e}")
        sys.exit(1)