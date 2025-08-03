# scraper.py (Advanced Version)
import requests
from bs4 import BeautifulSoup
import csv
import time # ### UPGRADE ### Import the time library for adding delays

# --- Step 1: Initialize ---
# Prepare a list to hold all the scraped book data from all pages.
all_books_data = []
# ### UPGRADE ### Define the base URL for constructing page links.
BASE_URL = "http://books.toscrape.com/"
# Define the headers to mimic a real browser visit.
headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36"}

# ### UPGRADE ### A dictionary to map text ratings to a numerical format.
RATING_MAP = {
    "One": "1/5",
    "Two": "2/5",
    "Three": "3/5",
    "Four": "4/5",
    "Five": "5/5"
}

# --- Step 2: Loop Through All Pages ---
# ### UPGRADE ### Loop from page 1 to 50 (51 is exclusive).
for page_num in range(1, 51):
    # Construct the URL for the current page.
    # The first page has a different URL structure, so we handle it.
    if page_num == 1:
        url = BASE_URL + "index.html"
    else:
        url = BASE_URL + f"catalogue/page-{page_num}.html"

    print(f"Scraping page {page_num}: {url}...")

    # Fetch the webpage for the current page.
    page = requests.get(url, headers=headers)

    # --- Step 3: Parse and Extract ---
    soup = BeautifulSoup(page.content, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.find("h3").find("a")["title"].strip()

        # ### UPGRADE ### Clean the price data.
        # Remove the '£' symbol and convert the price to a floating-point number.
        price_text = book.find("p", class_="price_color").text.strip()
        price = float(price_text.replace("£", ""))

        availability = book.find("p", class_="instock availability").text.strip()

        # ### UPGRADE ### Clean the rating data.
        # Get the text rating (e.g., 'Three').
        rating_text = book.find("p", class_="star-rating")["class"][1]
        # Use our RATING_MAP to convert it to "3/5" format.
        rating = RATING_MAP.get(rating_text, "N/A") # Use .get for safety

        # Store the cleaned data in a dictionary.
        book_data = {
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        }
        all_books_data.append(book_data)

    # ### UPGRADE ### Be a responsible scraper. Wait for a moment before the next request.
    time.sleep(0.5) # Wait for half a second

# --- Step 4: Save All Data to CSV ---
csv_headers = ["Title", "Price", "Availability", "Rating"]
csv_file = "all_books_data.csv" # New file name

with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=csv_headers)
    writer.writeheader()
    writer.writerows(all_books_data)

print(f"\n✅ Success! Scraped {len(all_books_data)} books from 50 pages.")
print(f"Data has been saved to '{csv_file}'.")

