import pandas as pd
from utils.load import save_to_csv, store_to_postgre
from unittest.mock import patch, MagicMock


def test_save_to_csv(tmp_path):
    df = pd.DataFrame({"col1": [1], "col2": ["test"]})
    filepath = tmp_path / "test_output.csv"
    save_to_csv(df, filepath=filepath)

    assert filepath.exists()
    loaded = pd.read_csv(filepath)
    assert loaded.equals(df)


@patch("utils.load.create_engine")
def test_store_to_postgre_success(mock_create_engine):
    mock_engine = MagicMock()
    mock_con = MagicMock()
    mock_engine.connect.return_value.__enter__.return_value = mock_con
    mock_create_engine.return_value = mock_engine

    df = pd.DataFrame({"col1": [1], "col2": ["data"]})
    result = store_to_postgre(df, db_url="postgresql://user:pass@localhost/db")

    assert result is True
    mock_con.__enter__().execute.assert_not_called()
