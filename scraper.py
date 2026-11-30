"""
Project 04: Web Scraper for Headlines & Quotes
Source: https://quotes.toscrape.com (practice website)
"""

import argparse
import json
import time
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "InternCircle-learning-project (student scraper; educational use)"
}
TIMEOUT = 10
QUOTE_SELECTOR = "div.quote"
TEXT_SELECTOR = "span.text"
AUTHOR_SELECTOR = "small.author"
TAGS_SELECTOR = "a.tag"
NEXT_SELECTOR = "li.next a"


def extract_quote(card):
    """Extract one quote record, checking selectors before reading text."""
    quote_element = card.select_one(TEXT_SELECTOR)
    author_element = card.select_one(AUTHOR_SELECTOR)

    if quote_element is None or author_element is None:
        return None

    return {
        "text": quote_element.get_text(strip=True),
        "author": author_element.get_text(strip=True),
        "tags": [tag.get_text(strip=True) for tag in card.select(TAGS_SELECTOR)],
    }


def scrape_quotes(max_pages=None, delay=1.0):
    """Scrape quote pages politely until the Next link disappears."""
    session = requests.Session()
    session.headers.update(HEADERS)

    url = BASE_URL
    quotes = []
    pages_scraped = 0

    try:
        while url and (max_pages is None or pages_scraped < max_pages):
            response = session.get(url, timeout=TIMEOUT)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            pages_scraped += 1

            for card in soup.select(QUOTE_SELECTOR):
                record = extract_quote(card)
                if record is not None:
                    quotes.append(record)

            next_link = soup.select_one(NEXT_SELECTOR)
            url = urljoin(BASE_URL, next_link["href"]) if (
                next_link is not None and next_link.get("href")
            ) else None

            # Wait only when another page will be requested.
            if url and delay > 0 and (max_pages is None or pages_scraped < max_pages):
                time.sleep(delay)

    except requests.RequestException as exc:
        print(f"\nNetwork/HTTP error while scraping: {exc}")
        print("The records collected so far will still be saved.")
    finally:
        session.close()

    return quotes, pages_scraped


def save_json(quotes, output_path):
    """Save records as UTF-8 JSON."""
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)


def save_text(quotes, output_path):
    """Save records in a readable text format."""
    with output_path.open("w", encoding="utf-8") as file:
        if not quotes:
            file.write("No quotes were collected. Check your internet connection and try again.\n")
            return

        for number, quote in enumerate(quotes, start=1):
            file.write(f"{number}. {quote['text']}\n")
            file.write(f"   Author: {quote['author']}\n")
            file.write(f"   Tags: {', '.join(quote['tags']) or 'None'}\n\n")


def print_summary(quotes, pages_scraped):
    """Print the required collection summary."""
    print("\n========== SCRAPING SUMMARY ==========")
    print(f"Pages visited : {pages_scraped}")
    print(f"Quotes saved  : {len(quotes)}")

    if not quotes:
        print("Most quoted author: Not available")
        print("Most common tag   : Not available")
        return

    authors = Counter(item["author"] for item in quotes)
    tags = Counter(tag for item in quotes for tag in item["tags"])

    author, author_count = authors.most_common(1)[0]
    print(f"Most quoted author: {author} ({author_count} quote(s))")

    if tags:
        tag, tag_count = tags.most_common(1)[0]
        print(f"Most common tag   : {tag} ({tag_count} occurrence(s))")
    else:
        print("Most common tag   : Not available")


def main():
    parser = argparse.ArgumentParser(
        description="Scrape practice quotes and save them as JSON and text."
    )
    parser.add_argument(
        "--max-pages", type=int, default=None,
        help="Maximum pages to scrape (default: all available pages)."
    )
    parser.add_argument(
        "--delay", type=float, default=1.0,
        help="Delay in seconds between page requests (default: 1)."
    )
    parser.add_argument(
        "--output-dir", default=".",
        help="Folder where quotes.json and quotes.txt will be saved."
    )
    args = parser.parse_args()

    if args.max_pages is not None and args.max_pages < 1:
        parser.error("--max-pages must be at least 1.")
    if args.delay < 0:
        parser.error("--delay cannot be negative.")

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Starting scraper: {BASE_URL}")
    print("Please wait; requests are made with a polite delay.")

    quotes, pages_scraped = scrape_quotes(args.max_pages, args.delay)

    json_path = output_dir / "quotes.json"
    text_path = output_dir / "quotes.txt"
    save_json(quotes, json_path)
    save_text(quotes, text_path)

    print(f"\nJSON saved to: {json_path.resolve()}")
    print(f"Text saved to: {text_path.resolve()}")
    print_summary(quotes, pages_scraped)


if __name__ == "__main__":
    main()
