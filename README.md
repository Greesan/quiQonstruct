# quiQonstruct

PDF form field extraction tool for business registration documents.

## Description

quiQonstruct extracts metadata from PDF form fields to help analyze and understand business registration forms from various agencies (SBA, state forms, federal forms, etc.).

## Features

- Extract form field metadata from PDF documents
- Support for various field types (text, checkboxes, dropdowns, etc.)
- JSON output for programmatic processing
- Generate labeled PDFs with field names for easy mapping
- Organized form collection for business registration workflows

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd quiQonstruct

# Install with uv (recommended)
uv sync

# Or install with pip
pip install -e .
```

## Usage

### Extract PDF Form Fields

```bash
# Using the command line tool
extract-pdf-fields path/to/form.pdf

# Or run the script directly
.venv/bin/python extract_all_fields.py path/to/form.pdf
```

This will create a JSON file in the `json_extracted/` directory containing all form field metadata.

### Generate Labeled PDFs

```bash
# Create PDFs with field names populated for easy reference
.venv/bin/python populate_field_names.py
```

This will process all PDFs in `SBA_Docs/` using their corresponding JSON metadata and create labeled versions in the `labeled_pdfs/` directory where each form field displays its internal field name.

### Example Output

```json
{
  "page_1": {
    "business_name": {
      "field_name": "business_name",
      "field_type_string": "Text",
      "field_value": "",
      "text_maxlen": 100,
      "is_required": true,
      "is_readonly": false,
      "multiline": false,
      "rect": [72, 650, 300, 670]
    }
  }
}
```

## Project Structure

- `extract_all_fields.py` - Main extraction script
- `populate_field_names.py` - Generate labeled PDFs with field names
- `SBA_Docs/` - SBA form documents and extracted metadata
- `collected_forms/` - Federal and state business registration forms
- `forms/` - Documentation of common business forms
- `json_extracted/` - Output directory for extracted JSON metadata (generated)
- `labeled_pdfs/` - Output directory for labeled PDF files (generated)

## Requirements

- Python 3.12+
- PyMuPDF (for PDF processing)

## License

MIT License

## Author

Greesan Gurumurthy (greenduderacecar@gmail.com)