Multi-Page Book Scraper
This project is a Python script that automatically scrapes data for all 1,000 books from the public demonstration website books.toscrape.com. It navigates through all 50 pages of the catalogue, extracts key details for each book, cleans the data, and saves it into a structured CSV file.

The Problem
Manually collecting data from websites is time-consuming and prone to errors. For example, a business might need to gather product information, prices, and stock levels from a competitor's website. This script demonstrates a solution by automating the entire data collection process for a large catalogue of books.

Features
Multi-Page Navigation: Automatically discovers and scrapes data from all 50 pages of the website.

Data Extraction: Scrapes four key pieces of information for each book:

Title

Price

Availability

Star Rating

Data Cleaning: Processes the raw data into a clean, usable format:

The price is converted to a number (e.g., £51.77 becomes 51.77).

The star rating is converted to a numerical format (e.g., "Three" becomes 3/5).

Responsible Scraping: Includes a delay between page requests to avoid overloading the website's server.

CSV Export: Saves the final, cleaned dataset of 1,000 books into a single CSV file named all_books_data.csv.

Technologies Used
Python: The core programming language for the script.

Requests: A Python library used to send HTTP requests and fetch the HTML content of the web pages.

BeautifulSoup: A Python library for parsing HTML and extracting the required data from it.

CSV: A Python standard library for reading and writing CSV files.

How to Run the Script
Prerequisites: Make sure you have Python 3 installed on your system.

Install Required Libraries: Open your terminal and run the following command to install requests and beautifulsoup4:

pip install requests beautifulsoup4

Run the Scraper: Navigate to the project directory in your terminal and execute the script:

python3 scraper.py

Output: The script will print its progress as it scrapes each page. When it's finished, a file named all_books_data.csv will be created in the same directory, containing the data for all 1,000 books.
