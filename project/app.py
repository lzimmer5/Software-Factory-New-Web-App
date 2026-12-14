from flask import Flask, redirect, render_template, request, url_for

import store


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["DATA_FILE"] = "data.json"
    if test_config:
        app.config.update(test_config)

    @app.route("/")
    def index():
        books = store.load_books(app.config["DATA_FILE"])
        return render_template("index.html", books=books)

    @app.route("/add", methods=["POST"])
    def add():
        title = request.form.get("title", "")
        author = request.form.get("author", "")
        try:
            store.add_book(app.config["DATA_FILE"], title, author)
        except ValueError:
            pass
        return redirect(url_for("index"))

    @app.route("/read/<int:book_id>", methods=["POST"])
    def read(book_id):
        store.mark_read(app.config["DATA_FILE"], book_id)
        return redirect(url_for("index"))

    return app


if __name__ == "__main__":
    create_app().run(debug=True, port=5050)
