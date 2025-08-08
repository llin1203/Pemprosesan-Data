import time
import requests
from bs4 import BeautifulSoup
import re

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36"
    )
}


def fetch_page_content(url):
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        print(f"Error saat mengambil {url}: {e}")
        return None


def extract_fashion_data(card):
    title_tag = card.find("h3", class_="product-title")
    price_tag = card.find("span", class_="price")
    rating_tag = card.find("p", string=lambda text: text and "Rating" in text)
    colors_tag = card.find(
        "p", string=lambda text: text and "Colors" in text and re.search(r"\d", text)
    )
    size_tag = card.find("p", string=lambda text: text and "Size" in text)
    gender_tag = card.find("p", string=lambda text: text and "Gender" in text)

    return {
        "title": title_tag.text if title_tag else None,
        "price": price_tag.text if price_tag else None,
        "rating": rating_tag.text if rating_tag else None,
        "colors": colors_tag.text if colors_tag else None,
        "size": size_tag.text if size_tag else None,
        "gender": gender_tag.text if gender_tag else None,
    }


def scrape_fashion_data(base_url, delay=1):
    all_data = []

    for page in range(1, 51):
        if page == 1:
            url = base_url
        else:
            url = f"{base_url}/page{page}"

        print(f"Scraping {url}")
        content = fetch_page_content(url)
        if not content:
            continue

        soup = BeautifulSoup(content, "html.parser")
        cards = soup.find_all("div", class_="collection-card")
        page_data = [extract_fashion_data(card) for card in cards]
        all_data.extend(page_data)

        if len(all_data) >= 1000:
            all_data = all_data[:1000]
            break

        time.sleep(delay)

    return all_data


def get_fashion_data():
    base_url = "https://fashion-studio.dicoding.dev"
    return scrape_fashion_data(base_url)
