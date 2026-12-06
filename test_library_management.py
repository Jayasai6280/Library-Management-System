
import pandas as pd
from pathlib import Path
import library_management as lm


def test_load_books(monkeypatch):
    monkeypatch.setattr(lm, "DATA_FILE", Path("books.csv"))

    data = lm.load_books()

    assert data is not None
    assert len(data) == 10
    assert "Title" in data.columns


def test_search_book():
    data = pd.DataFrame({
        "Book_ID": [101, 102],
        "Title": ["Python Basics", "Data Science"],
        "Author": ["John", "Mark"],
        "Category": ["Programming", "Data Science"],
        "Available_Copies": [5, 3]
    })

    result = lm.search_book(data, "Python")

    assert len(result) == 1
    assert result.iloc[0]["Title"] == "Python Basics"


def test_issue_book():
    data = pd.DataFrame({
        "Book_ID": [101],
        "Title": ["Python Basics"],
        "Author": ["John"],
        "Category": ["Programming"],
        "Available_Copies": [5]
    })

    updated = lm.issue_book(data, 101)

    assert updated.loc[0, "Available_Copies"] == 4


def test_return_book():
    data = pd.DataFrame({
        "Book_ID": [101],
        "Title": ["Python Basics"],
        "Author": ["John"],
        "Category": ["Programming"],
        "Available_Copies": [4]
    })

    updated = lm.return_book(data, 101)

    assert updated.loc[0, "Available_Copies"] == 5


def test_invalid_book_id():
    data = pd.DataFrame({
        "Book_ID": [101],
        "Title": ["Python Basics"],
        "Author": ["John"],
        "Category": ["Programming"],
        "Available_Copies": [5]
    })

    updated = lm.issue_book(data, 999)

    assert updated.loc[0, "Available_Copies"] == 5
