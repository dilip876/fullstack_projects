from flask import render_template, redirect, url_for
from database.models import Book
from database.db import db

def register_routes(app):

    @app.route('/')
    def index():
        books = Book.query.all()
        return render_template('index.html', books=books)

    @app.route('/rent/<int:id>')
    def rent_book(id):
        book = db.session.get(Book, id)
        if book and book.status == "Available":
            book.status = "Rented"
            db.session.commit()
        return redirect(url_for('index'))

    @app.route('/return/<int:id>')
    def return_book(id):
        book = db.session.get(Book, id)
        if book and book.status == "Rented":
            book.status = "Available"
            db.session.commit()
        return redirect(url_for('index'))