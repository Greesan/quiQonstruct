#!/usr/bin/env python3
"""
Populate PDF form fields with their field names for easy identification and mapping.
"""

import fitz
import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional


def load_json_metadata(json_dir: str = "json_extracted") -> Dict[str, Dict]:
    """
    Load all JSON metadata files from the specified directory.

    Args:
        json_dir: Directory containing JSON metadata files

    Returns:
        Dictionary mapping PDF basename to field metadata
    """
    metadata = {}
    json_path = Path(json_dir)

    if not json_path.exists():
        raise FileNotFoundError(f"JSON directory '{json_dir}' not found")

    for json_file in json_path.glob("*.json"):
        pdf_basename = json_file.stem  # Remove .json extension
        with open(json_file, 'r') as f:
            metadata[pdf_basename] = json.load(f)

    return metadata


def truncate_field_name(field_name: str, max_length: int) -> str:
    """
    Truncate field name to specified length if needed.

    Args:
        field_name: Original field name
        max_length: Maximum allowed length (0 means no limit)

    Returns:
        Truncated field name
    """
    if max_length <= 0:
        return field_name

    if len(field_name) <= max_length:
        return field_name

    # Truncate and add ellipsis if there's room
    if max_length > 3:
        return field_name[:max_length-3] + "..."
    else:
        return field_name[:max_length]


def populate_pdf_fields(pdf_path: str, metadata: Dict, output_path: str) -> None:
    """
    Populate PDF form fields with their field names.

    Args:
        pdf_path: Path to the input PDF file
        metadata: Field metadata from JSON
        output_path: Path for the output PDF file
    """
    doc = fitz.open(pdf_path)
    radio_groups_checked = set()  # Track which radio groups we've already checked

    for page_num in range(len(doc)):
        page = doc[page_num]
        page_key = f"page_{page_num + 1}"

        # Skip if no metadata for this page
        if page_key not in metadata:
            continue

        page_metadata = metadata[page_key]
        widgets = page.widgets()

        for widget in widgets:
            field_name = widget.field_name

            # Skip if no metadata for this field
            if field_name not in page_metadata:
                continue

            field_data = page_metadata[field_name]

            # Skip read-only fields
            if field_data.get("is_readonly", False):
                continue

            # Get max length for truncation
            max_length = field_data.get("text_maxlen", 0)
            truncated_name = truncate_field_name(field_name, max_length)

            # Handle different field types
            field_type = widget.field_type_string

            if field_type == "Text":
                # Set text field value to field name
                widget.field_value = truncated_name
                widget.update()

            elif field_type == "CheckBox":
                # Check the checkbox and set value if possible
                widget.field_value = True
                if hasattr(widget, 'button_caption'):
                    # Some checkboxes might allow setting caption
                    widget.button_caption = truncated_name
                widget.update()

            elif field_type in ["RadioButton", "Button"]:
                # For radio buttons, only check one per group
                # Use field name as group identifier (radio buttons in same group often share base name)
                group_base = field_name.split('_')[0] if '_' in field_name else field_name

                if group_base not in radio_groups_checked:
                    widget.field_value = True
                    radio_groups_checked.add(group_base)
                    widget.update()

            elif field_type in ["Choice", "ListBox", "ComboBox"]:
                # For dropdowns/listboxes, try to set the field name as value
                widget.field_value = truncated_name
                widget.update()

    # Save the modified PDF
    doc.save(output_path)
    doc.close()


def main():
    """
    Main function to process all PDF files.
    """
    # Configuration
    json_dir = "json_extracted"
    pdf_dir = "SBA_Docs"
    output_dir = "labeled_pdfs"

    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)

    try:
        # Load all JSON metadata
        print("Loading JSON metadata...")
        metadata = load_json_metadata(json_dir)
        print(f"✓ Loaded metadata for {len(metadata)} PDF files")

        # Process each PDF file
        pdf_path = Path(pdf_dir)
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF directory '{pdf_dir}' not found")

        for pdf_file in pdf_path.glob("*.pdf"):
            pdf_basename = pdf_file.stem

            if pdf_basename not in metadata:
                print(f"⚠ No metadata found for {pdf_file.name}, skipping...")
                continue

            output_file = Path(output_dir) / f"{pdf_basename}_labeled.pdf"

            print(f"Processing {pdf_file.name}...")
            populate_pdf_fields(str(pdf_file), metadata[pdf_basename], str(output_file))
            print(f"✓ Created {output_file}")

        print(f"\n✓ All PDFs processed successfully!")
        print(f"Labeled PDFs saved to: {output_dir}/")

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())