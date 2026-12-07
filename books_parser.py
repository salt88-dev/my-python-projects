import requests
from bs4 import BeautifulSoup
response = requests.get("http://books.toscrape.com/")
response.encoding = 'utf-8'
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_ = "product_pod")
for book in books:
    title_tag = book.find("h3").find("a")
    title = title_tag["title"]
    price_tag = book.find("p", class_ = "price_color")
    price = price_tag.text
    print(f"Название: {title} | Цена: {price}")























