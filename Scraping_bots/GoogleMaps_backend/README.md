# Google Maps Scraper

A Python tool that extracts business data from Google Maps, including name, phone number, email, website, and profile link. The script uses Playwright for browser automation and BeautifulSoup for HTML parsing.

---

## **Features**

* Extracts:

  * Business Name
  * Phone Number
  * Email (from Google Maps profile + business website)
  * Website URL
  * Google Maps Profile Link
* Saves results into **CSV** and **Excel (.xlsx)**
* Uses stored cookies to avoid blocks
* Works with Playwright automated browser

---

## **Installation**

Install required packages:

```bash
pip install playwright bs4 pandas
playwright install
```

If using Google API or gspread (optional), install:

```bash
pip install gspread oauth2client
```

---

## **How to Run**

Run the script:

```bash
python scraper.py
```

The script will ask:

```
enter the file path: /Users/moiz/Desktop/maps_output
enter the url: https://www.google.com/maps/search/dentists+texas/
```

This creates:

* `/Users/moiz/Desktop/maps_output.csv`
* `/Users/moiz/Desktop/maps_output.xlsx`

---

## **Script Workflow**

### **1. get_html(url)**

* Opens Google Maps in Playwright browser
* Waits for you to manually verify/click if needed
* Returns page HTML

### **2. get_maps_links(html)**

* Extracts all business profile links (`class="hfpxzc"`)

### **3. extract_website(url)**

* Visits extracted website to find email using regex

### **4. get_maps_info(links)**

* Scrapes each profile for:

  * name
  * phone number
  * email
  * website
  * maps link
* Saves data into CSV

### **5. Convert CSV → Excel**

* Automatically converts generated CSV file to `.xlsx` format

---

## **Output Example**

| name            | phone_num       | email                                           | website                                        | maps_link       |
| --------------- | --------------- | ----------------------------------------------- | ---------------------------------------------- | --------------- |
| ABC Dental Care | +1 555 234 8899 | [info@abcdental.com](mailto:info@abcdental.com) | [https://abcdental.com](https://abcdental.com) | Google Maps URL |

---

## **Important Notes**

* Google Maps can block scraping; script uses cookies + manual pause
* Some businesses hide contact info → result becomes `not found`
* Email extraction from websites depends on accessible HTML

---

## **Recommended Folder Structure**

```
Maps_Scraper/
│── scraper.py
│── cookies.json   (auto-created)
```

---

## **Customization**

You can modify:

* User-Agent
* Cookies path
* Regex for phone/emails
* Output file structure

---

## **Future Improvements**

* Add scrolling for more results
* Add proxy rotation
* Add headless/visible mode toggle
* Add logging system

---

## **License**

Free to use and modify.
