#website: https://quotes.toscrape.com/

import requests
from bs4 import BeautifulSoup
import csv

url="https://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all(class_="quote")
save_quotes = []

for quote in quotes:
    say = quote.find(class_="text").text[1:-1]
    author = quote.find(class_="author").text.strip()

    tag_elements = quote.find_all("a", class_="tag")
    tags = [tag.text for tag in tag_elements]

    save_quotes.append({
        "quote": say,
        "author": author,
        "tags": tags
    })
    print(f'{say} , {author}, {tags}')

with open("Web Scrape\\saved_quotes_page1.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["quote", "author", "tags"])
    writer.writeheader()
    writer.writerows(save_quotes)