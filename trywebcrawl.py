import requests
from bs4 import BeautifulSoup
import csv

# CSV setup
filename = "Web Scrape\\books_all_pages.csv"
fieldnames = ["title", "price", "availability", "rating"]

with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()

    # Loop through pages 1 to 5
    for page in range(1, 6):
        print(f"Scraping page {page}...")

        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text.strip()
            availability = book.find("p", class_="instock availability").get_text(strip=True)

            rating_tag = book.find("p", class_="star-rating")
            rating = rating_tag["class"][1] if len(rating_tag["class"]) > 1 else None

            writer.writerow({
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating
            })

print("Done! All pages saved to:", filename)
