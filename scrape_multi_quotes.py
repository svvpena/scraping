#website: https://quotes.toscrape.com/page/1/

import requests
from bs4 import BeautifulSoup
import csv


saved_quotes=0
pages=1
move=True

filename = "Web Scrape\\saved_multi_quotes.csv"
fieldnames = ["quote", "author", "tags"]

with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()

    while move:
        url=f"https://quotes.toscrape.com/page/{pages}/"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all(class_="quote")

        if not quotes:
            print(f'No more quotes in page {pages}')
            move=False
        else:
            for quote in quotes:
                say = quote.find(class_="text").text[1:-1]
                author = quote.find(class_="author").text.strip()

                tag_elements = quote.find_all("a", class_="tag")
                tags = [tag.text for tag in tag_elements]

                writer.writerow({
                    "quote": say,
                    "author": author,
                    "tags": tags
                })
                saved_quotes += 1
            print(f'Scanning page {pages}')
        
        pages += 1

print(f'Saves {saved_quotes} quotes in file {filename}.')






