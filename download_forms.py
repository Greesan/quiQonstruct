#!/usr/bin/env python3
"""
Script to download business formation forms from various states and validate them.
"""

import requests
import os
from pathlib import Path
import time

def download_file(url, local_path, description=""):
    """Download a file from URL to local path with validation."""
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        # Check if it's actually a PDF
        content_type = response.headers.get('content-type', '')
        if 'application/pdf' not in content_type and not url.endswith('.pdf'):
            print(f"Warning: {description} - Content type is {content_type}, not PDF")

        # Save file
        with open(local_path, 'wb') as f:
            f.write(response.content)

        # Verify file size
        if os.path.getsize(local_path) < 1000:
            print(f"Warning: {description} - File size is suspiciously small ({os.path.getsize(local_path)} bytes)")
            return False

        print(f"✓ Downloaded: {description} ({os.path.getsize(local_path)} bytes)")
        return True

    except Exception as e:
        print(f"✗ Failed to download {description}: {e}")
        return False

def main():
    base_dir = Path("/home/grees/greesCoding/claude-projects/quiQonstruct/collected_forms")

    # Federal forms (already downloaded, but let's verify)
    federal_forms = [
        ("https://www.irs.gov/pub/irs-pdf/fss4.pdf", "federal_forms/ss4.pdf", "IRS Form SS-4"),
        ("https://www.irs.gov/pub/irs-pdf/f2553.pdf", "federal_forms/f2553.pdf", "IRS Form 2553"),
        ("https://www.irs.gov/pub/irs-pdf/f8832.pdf", "federal_forms/f8832.pdf", "IRS Form 8832"),
    ]

    # State forms - starting with commonly known working URLs
    state_forms = [
        # Delaware - trying direct form access
        ("https://corp.delaware.gov/forms/", "delaware/forms_page.html", "Delaware Forms Page"),

        # Texas - known working URLs
        ("https://www.sos.state.tx.us/corp/forms/201_boc.pdf", "texas/certificate_formation_llc.pdf", "Texas LLC Certificate of Formation"),
        ("https://www.sos.state.tx.us/corp/forms/401_boc.pdf", "texas/certificate_formation_corp.pdf", "Texas Corp Certificate of Formation"),

        # Florida
        ("https://dos.myflorida.com/media/693254/cr2e041.pdf", "florida/articles_incorporation.pdf", "Florida Articles of Incorporation"),

        # New York
        ("https://www.dos.ny.gov/forms/corporations/1336-f-l.pdf", "new_york/articles_organization_llc.pdf", "NY LLC Articles of Organization"),
        ("https://www.dos.ny.gov/forms/corporations/1511-f.pdf", "new_york/certificate_incorporation.pdf", "NY Certificate of Incorporation"),

        # Pennsylvania
        ("https://www.dos.pa.gov/BusinessCharities/Business/Resources/Documents/DSCB%2015-134A.pdf", "pennsylvania/certificate_organization_llc.pdf", "PA LLC Certificate of Organization"),

        # Illinois
        ("https://www.cyberdriveillinois.com/forms/LLC%20Articles%20of%20Organization.pdf", "illinois/llc_articles_organization.pdf", "IL LLC Articles of Organization"),

        # Ohio
        ("https://businessservices.ohiosos.gov/forms/533.pdf", "ohio/articles_organization_llc.pdf", "OH LLC Articles of Organization"),

        # Georgia
        ("https://corp.sos.ga.gov/FormMgmt/download/16", "georgia/articles_organization_llc.pdf", "GA LLC Articles of Organization"),

        # North Carolina
        ("https://www.sosnc.gov/forms/by_title/_Business_Registration", "north_carolina/forms_page.html", "NC Business Forms Page"),

        # Michigan
        ("https://www.michigan.gov/documents/lara/MICH_Corj2_-_Articles_of_Incorporation_with_Instructions_-_01102018_612163_7.pdf", "michigan/articles_incorporation.pdf", "MI Articles of Incorporation"),
    ]

    print("Starting form download process...")

    # Download federal forms (verify existing downloads)
    print("\n=== Federal Forms ===")
    for url, path, description in federal_forms:
        local_path = base_dir / path
        if local_path.exists():
            print(f"✓ Already exists: {description}")
        else:
            download_file(url, local_path, description)
        time.sleep(1)  # Be respectful to servers

    # Download state forms
    print("\n=== State Forms ===")
    for url, path, description in state_forms:
        local_path = base_dir / "state_forms" / path
        local_path.parent.mkdir(parents=True, exist_ok=True)
        download_file(url, local_path, description)
        time.sleep(2)  # Be more respectful to state servers

    print("\nDownload process completed!")
    print("\nNext steps:")
    print("1. Manually verify downloaded files are actual PDFs")
    print("2. Find correct URLs for failed downloads")
    print("3. Extract fields using PyMuPDF script")

if __name__ == "__main__":
    main()