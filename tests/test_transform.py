import pandas as pd
from utils.transform import transform_data


def test_transform_data_filters_and_converts_correctly():
    data = [
        {
            "title": "Stylish Hat",
            "price": "$25.00",
            "rating": "4.0",
            "colors": "2",
            "size": "L",
            "gender": "Male",
        },
        {
            "title": "unknown product",
            "price": "$15.00",
            "rating": "3.5",
            "colors": "1",
            "size": "S",
            "gender": "Female",
        },
    ]

    df = transform_data(data, exchange_rate=15000)

    assert df.shape[0] == 1
    row = df.iloc[0]
    assert row["title"] == "Stylish Hat"
    assert row["price"] == 375000
    assert isinstance(row["timestamp"], pd.Timestamp)
