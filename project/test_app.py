import json

from app import create_app
import store


def make_app(tmp_path):
    data_file = tmp_path / "data.json"
    app = create_app({"TESTING": True, "DATA_FILE": str(data_file)})
    return app, data_file


def test_index_empty_list_shows_page(tmp_path):
    app, _ = make_app(tmp_path)
    client = app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    text = resp.get_data(as_text=True)
    assert "Reading List" in text
    assert 'action="/add"' in text


def test_index_shows_existing_books_with_status(tmp_path):
    app, data_file = make_app(tmp_path)
    store.add_book(str(data_file), "Dune", "Frank Herbert")
    client = app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    text = resp.get_data(as_text=True)
    assert "Dune" in text
    assert "Frank Herbert" in text
    assert "Unread" in text
    assert 'action="/read/1"' in text


def test_post_add_creates_unread_book_and_redirects(tmp_path):
    app, data_file = make_app(tmp_path)
    client = app.test_client()
    resp = client.post(
        "/add",
        data={"title": "Emma", "author": "Jane Austen"},
        follow_redirects=True,
    )
    assert resp.status_code == 200
    text = resp.get_data(as_text=True)
    assert "Emma" in text
    assert "Jane Austen" in text
    books = store.load_books(str(data_file))
    assert len(books) == 1
    assert books[0]["title"] == "Emma"
    assert books[0]["author"] == "Jane Austen"
    assert books[0]["read"] is False


def test_post_add_with_empty_title_is_ignored(tmp_path):
    app, data_file = make_app(tmp_path)
    client = app.test_client()
    resp = client.post(
        "/add",
        data={"title": "   ", "author": "Someone"},
        follow_redirects=True,
    )
    assert resp.status_code == 200
    assert store.load_books(str(data_file)) == []


def test_post_read_marks_book_as_read(tmp_path):
    app, data_file = make_app(tmp_path)
    store.add_book(str(data_file), "Dune", "Frank Herbert")
    client = app.test_client()
    resp = client.post("/read/1", follow_redirects=True)
    assert resp.status_code == 200
    books = store.load_books(str(data_file))
    assert books[0]["read"] is True
    assert 'action="/read/1"' not in resp.get_data(as_text=True)
