from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(100), nullable=False)
    name = db.Column(db.String(100), nullable=False)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Добавление новой книги
        author = request.form.get('author')
        name = request.form.get('name')
        if author and name:
            new_book = Book(author=author, name=name)
            db.session.add(new_book)
            db.session.commit()
        return redirect(url_for('index'))

    books = Book.query.all()
    return render_template('index.html', books=books)


@app.route('/clear', methods=['POST'])
def clear():
    # Очистка всех книг
    Book.query.delete()
    db.session.commit()
    return redirect(url_for('index'))


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
