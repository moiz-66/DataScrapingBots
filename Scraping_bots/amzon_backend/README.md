# Amazon Product Scraper (Playwright + BeautifulSoup + Google Sheets)

## Simple Meaning

This project opens Amazon pages using Playwright, grabs product details with BeautifulSoup, and saves them directly to Google Sheets.

## What This Project Does

* Opens Amazon product list pages using Playwright.
* Extracts product links.
* Opens each product page and scrapes:

  * Product name
  * Description
  * Price
  * Image URL
  * Product URL
* Saves all scraped data to a Google Sheet.
* Automatically adds headers and clears old sheet data.
* Handles pagination for multiple pages.

---

## How It Works (Short + Direct)

### 1. **Playwright loads the page**

* Uses Chrome browser automation.
* Spoofs a user-agent.
* Checks for CAPTCHA/block.

### 2. **BeautifulSoup parses HTML**

* Finds product cards.
* Extracts all product details.

### 3. **Google Sheets API writes data**

* Clears the sheet first.
* Adds headers.
* Appends each product row.

### 4. **Pagination**

* If "Next" button exists, script continues scraping.

---

## Requirements

Install these modules:

```
pip install gspread oauth2client playwright bs4
playwright install
```

Also create: `keys.json` for Google Sheets API.

---

## How to Use

### 1. Put your Amazon URL inside `main()`

```
url = "YOUR_AMAZON_URL_HERE"
```

### 2. Add your Google Sheet name in:

```
sheet_name = 'amazon-csv'
```

### 3. Run the script:

```
python your_script.py
```

---

## Output Example

Each row saved into Google Sheets:

```
name | description | price | product_url | image_url
```

---

## Notes

* Amazon blocks fast scraping, so timing + user-agent matters.
* Playwright avoids most blocks.
* Script tries to avoid CAPTCHA.

---

## Troubleshooting

### 1. Getting CAPTCHA?

* Increase delays.
* Change user-agent.

### 2. Empty Data?

* Selector might be changed.

### 3. Google Sheets not updating?

* Check `keys.json` permissions.

---

## Project Structure

```
project/
├── scraper.py
├── keys.json
├── amazon_storage.json
└── README.md
```

---

## License

Free to use and modify.
