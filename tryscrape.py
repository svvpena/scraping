import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

rows = []

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text.strip()
    availability = book.find("p", class_="instock availability").get_text(strip=True)

    # rating is stored in a class name like: <p class="star-rating Three">
    rating_tag = book.find("p", class_="star-rating")
    rating = rating_tag["class"][1] if len(rating_tag["class"]) > 1 else None

    rows.append({
        "title": title,
        "price": price,
        "availability": availability,
        "rating": rating
    })

# 🔽 Save to CSV
with open("Web Scrape\\sbooks_page1.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price", "availability", "rating"])
    writer.writeheader()
    writer.writerows(rows)

print("Saved", len(rows), "books to books_page1.csv")
