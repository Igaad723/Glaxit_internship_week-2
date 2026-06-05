import requests
from bs4 import BeautifulSoup

base_url = "https://quotes.toscrape.com/page/{}/"

def fetch_quotes(page):
    url = base_url.format(page)

    response = requests.get(url)

    if response.status_code != 200:
        return None, None

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    return quotes, authors