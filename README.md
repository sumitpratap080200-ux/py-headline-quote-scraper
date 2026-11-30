# py-headline-quote-scraper
# Project : Web Scraper for Headlines & Quotes

**Language:** Python  
**Libraries:** `requests`, `beautifulsoup4`  
**Practice source:** https://quotes.toscrape.com/

## 1. Project overview

This project collects quotes from the public practice website Quotes to Scrape. It uses
HTTP requests to fetch HTML, BeautifulSoup CSS selectors to extract quote text, author
and tags, and saves the collected records in JSON and readable text files.

## 2. Requirements

- Python 3.9 or newer
- Internet connection
- Visual Studio Code (or another Python editor)

## 3. Open the project in VS Code

1. Extract `Project_04_Web_Scraper.zip`.
2. Open the extracted `project_4_web_scraper` folder in VS Code.
3. Open **Terminal → New Terminal**.

## 4. Create and activate a virtual environment (recommended)

**Windows PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

## 5. Install libraries

```bash
python -m pip install -r requirements.txt
```

## 6. Run the project

Scrape all available pages:

```bash
python scraper.py
```

For a quick test of only two pages:

```bash
python scraper.py --max-pages 2
```

Choose another output folder:

```bash
python scraper.py --output-dir output
```

The program creates/updates:

- `quotes.json` — structured JSON records
- `quotes.txt` — readable quote, author and tag records

Both files are written in UTF-8.

## 7. Example output format

The exact quotes depend on the website when you run the program. A record in
`quotes.json` has this structure:

```json
[
  {
    "text": "Example quote text",
    "author": "Example Author",
    "tags": ["example", "learning"]
  }
]
```

The terminal summary reports the number of pages visited, total quotes collected,
the most quoted author and the most common tag.

## 8. How the program works

1. Sends an HTTP GET request with a descriptive User-Agent and a 10-second timeout.
2. Checks HTTP errors using `raise_for_status()`.
3. Parses the returned HTML with BeautifulSoup.
4. Selects quote cards using `div.quote`.
5. Extracts text, author and tags after checking that required elements exist.
6. Follows the Next link until it disappears (or the optional page limit is reached).
7. Waits one second between page requests by default.
8. Saves JSON and text files and prints a collection summary.

## 9. Responsible scraping rules

- This project uses `quotes.toscrape.com`, a website provided for scraping practice.
- Do not use this code to scrape personal data or pages behind a login.
- Before scraping another website, read its terms of service and `robots.txt`.
- Keep requests slow; the default delay is one second between pages.
- Do not bypass access controls or restrictions.

## 10. Troubleshooting

**`ModuleNotFoundError`**  
Activate the virtual environment and run `python -m pip install -r requirements.txt`.

**Connection or HTTP error**  
Check your internet connection and try again. The program reports the error and saves
any records collected before the failure.

**No quotes collected**  
Check the website is reachable and inspect its HTML selectors. Websites can change
their page structure.

## 11. Files included

- `scraper.py` — main program
- `requirements.txt` — dependencies
- `README.md` — setup, usage and project explanation
- `quotes.json` — initial empty output file; populated when the scraper runs
- `quotes.txt` — initial output placeholder; populated when the scraper runs

---

