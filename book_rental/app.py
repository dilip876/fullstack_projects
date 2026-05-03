from flask import Flask, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database config (SQLite)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Model
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    author = db.Column(db.String(100))
    status = db.Column(db.String(20), default="Available")


# Create DB and add sample books
with app.app_context():
    db.create_all()

    if Book.query.count() == 0:
        db.session.add(Book(title="Harry Potter", author="J.K. Rowling"))
        db.session.add(Book(title="The Alchemist", author="Paulo Coelho"))
        db.session.commit()


# 🔹 HOME PAGE
@app.route('/')
def index():
    books = Book.query.all()
    return render_template('index.html', books=books)


# 🔹 ADD BOOK
@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']

        new_book = Book(title=title, author=author)
        db.session.add(new_book)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('add.html')


# 🔹 RENT BOOK
@app.route('/rent/<int:id>')
def rent_book(id):
    book = db.session.get(Book, id)
    if book and book.status == "Available":
        book.status = "Rented"
        db.session.commit()
    return redirect(url_for('index'))


# 🔹 RETURN BOOK
@app.route('/return/<int:id>')
def return_book(id):
    book = db.session.get(Book, id)
    if book and book.status == "Rented":
        book.status = "Available"
        db.session.commit()
    return redirect(url_for('index'))


# 🔹 DELETE BOOK
@app.route('/delete/<int:id>')
def delete_book(id):
    book = db.session.get(Book, id)
    if book:
        db.session.delete(book)
        db.session.commit()
    return redirect(url_for('index'))


# RUN APP
if __name__ == '__main__':
    app.run(debug=True)