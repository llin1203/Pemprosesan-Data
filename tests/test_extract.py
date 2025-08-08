from bs4 import BeautifulSoup
from utils.extract import extract_fashion_data


def test_extract_fashion_data_complete():
    html = """
    <div class="collection-card">
        <h3 class="product-title">Cool Jacket</h3>
        <span class="price">$59.99</span>
        <div class="product-details">
            <p>Rating: 4.5</p>
            <p>Colors: 3</p>
            <p>Size: M</p>
            <p>Gender: Unisex</p>
        </div>
    </div>
    """
    soup = BeautifulSoup(html, "html.parser")
    card = soup.find("div", class_="collection-card")
    result = extract_fashion_data(card)

    assert result["title"] == "Cool Jacket"
    assert result["price"] == "$59.99"
    assert result["rating"] == "Rating: 4.5"
    assert result["colors"] == "Colors: 3"
    assert result["size"] == "Size: M"
    assert result["gender"] == "Gender: Unisex"
