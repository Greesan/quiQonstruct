# Collected Forms Directory Structure

## Organization

### `/state_forms/`
Contains business formation forms from the 10 most populous US states:
- `california/` - CA Secretary of State forms
- `texas/` - TX Secretary of State forms
- `florida/` - FL Division of Corporations forms
- `new_york/` - NY Division of Corporations forms
- `pennsylvania/` - PA Department of State forms
- `illinois/` - IL Secretary of State forms
- `ohio/` - OH Secretary of State forms
- `georgia/` - GA Corporations Division forms
- `north_carolina/` - NC Secretary of State forms
- `michigan/` - MI Department of Licensing forms

**Forms collected per state:**
- Articles of Organization (LLC formation)
- Articles of Incorporation (Corporation formation)
- Name Reservation forms
- Registered Agent designation forms (if separate)

### `/federal_forms/`
Contains federal business formation and tax forms:
- IRS Form SS-4 (EIN Application)
- IRS Form 2553 (S-Corporation Election)
- IRS Form 8832 (Entity Classification Election)
- FinCEN BOI documentation (online-only form guidance)

### `/local_forms/california_cities/`
Contains business license and permit forms from:
- Los Angeles
- San Diego
- San Jose
- San Francisco
- Fresno
- Sacramento
- Long Beach
- Oakland
- Bakersfield
- Anaheim
- San Mateo

**Forms collected per city:**
- General business license applications
- Home-based business permits
- Zoning compliance forms
- Signage permit applications (where available as separate PDFs)

## Usage

All PDF forms in this directory will be processed through the PyMuPDF field extraction script to generate JSON field definitions for the chat agent system.

## Status

Created: $(date)
Last Updated: $(date)