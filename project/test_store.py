import json

import pytest

from store import load_books, save_books, add_book, mark_read


def test_load_books_missing_file_returns_empty_list(tmp_path):
    path = tmp_path / "missing.json"
    assert load_books(str(path)) == []


def test_add_book_assigns_ids_and_persists(tmp_path):
    path = str(tmp_path / "data.json")
    first = add_book(path, "  Dune  ", " Frank Herbert ")
    second = add_book(path, "Emma", "Jane Austen")

    assert first == {"id": 1, "title": "Dune", "author": "Frank Herbert", "read": False}
    assert second["id"] == 2
    assert second["read"] is False

    stored = load_books(path)
    assert len(stored) == 2
    assert stored[0]["title"] == "Dune"
    assert stored[1]["author"] == "Jane Austen"


def test_add_book_rejects_empty_title_or_author(tmp_path):
    path = str(tmp_path / "data.json")
    with pytest.raises(ValueError):
        add_book(path, "   ", "Some Author")
    with pytest.raises(ValueError):
        add_book(path, "Some Title", "")
    assert load_books(path) == []


def test_mark_read_updates_book_and_persists(tmp_path):
    path = str(tmp_path / "data.json")
    book = add_book(path, "Dune", "Frank Herbert")

    updated = mark_read(path, book["id"])
    assert updated is not None
    assert updated["id"] == book["id"]
    assert updated["read"] is True

    stored = load_books(path)
    assert stored[0]["read"] is True


def test_mark_read_unknown_id_returns_none(tmp_path):
    path = str(tmp_path / "data.json")
    add_book(path, "Dune", "Frank Herbert")
    assert mark_read(path, 999) is None
    assert load_books(path)[0]["read"] is False


def test_save_and_load_round_trip(tmp_path):
    path = str(tmp_path / "data.json")
    books = [{"id": 1, "title": "Emma", "author": "Jane Austen", "read": True}]
    save_books(path, books)
    assert load_books(path) == books
    with open(path, "r", encoding="utf-8") as f:
        assert json.load(f) == books
