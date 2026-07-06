from flask import Flask, render_template
from flask_migrate import Migrate

from models import db, Author, Book

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///library.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate = Migrate(app, db)

@app.route("/")
def index():
    return "Welcome to the Library App!"

@app.route("/seed")
def seed():

    author1 = Author(name="George Orwell")
    author2 = Author(name="J.K Rowling")

    db.session.add(author1)
    db.session.add(author2)

    db.session.commit()

    book1 = Book(title="1984", author_id=author1.id)
    book2 = Book(title="Animal Farm", author_id=author1.id)
    book3 = Book(title="Harry Potter", author_id=author2.id)

    db.session.add_all([book1, book2, book3])

    db.session.commit()

    return "Database Seeded!"

@app.route("/authors")
def authors():

    authors = Author.query.all()

    return render_template(
        "authors.html",
        authors=authors
    )

@app.route("/books")
def books():

    books = Book.query.all()

    return render_template(
        "books.html",
        books=books
    )

if __name__ == "__main__":
    app.run(debug=True)
