# Indiamart Supplier Scraper

A Selenium-based web scraper that extracts supplier and product data from IndiaMart's business directory.

## What it does

- Scrapes 1500+ product categories from IndiaMart's directory
- Extracts supplier details: company name, product, price, and profile URL
- Exports data to CSV, JSON, and Excel formats

## Tech Stack

- Python 3.11
- Selenium + WebDriver Manager
- BeautifulSoup4
- Pandas

## Project Structure
indiamart-scraper/
├── main.py          # Entry point
├── scraper.py       # Core scraping logic
├── exporter.py      # CSV, JSON, Excel export
├── requirements.txt
└── output/          # Generated data files

## Setup

```bash
pip install -r requirements.txt
python main.py
```

## Requirements

- Python 3.8+
- Google Chrome installed

## Output

Exports structured supplier data:

| company | product | price | url | category |
|---------|---------|-------|-----|----------|
| Medinest Pharma | Bolkonan 500mg | Rs. 2,800/Piece | ... | Pharmaceutical Medicines |

## Notes

- Uses headless Chrome to bypass JavaScript rendering
- Targets `/impcat/` URLs for actual supplier listings
- 2 second delay between requests to avoid rate limiting