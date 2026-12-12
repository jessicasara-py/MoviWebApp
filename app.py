import os
from flask import Flask, render_template, request, redirect, url_for
from data_manager import DataManager
from models import db, Movie

# Flask application
app = Flask(__name__)

# Database configuration
basedir = os.path.abspath(os.path.dirname(__file__))

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"sqlite:///{os.path.join(basedir, 'data/movies.db')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Initialize DataManager
data_manager = DataManager()


# Home route
@app.route('/')
def home():
    users = data_manager.get_users()
    return render_template('index.html', users=users)


# add users route
@app.route('/users', methods=['POST'])
def add_user():
    name = request.form.get('name')

    if name:
        data_manager.create_user(name)

    return redirect(url_for('home'))


@app.route('/users/<int:user_id>/movies')
def user_movies(user_id):
    movies = data_manager.get_movies(user_id)
    return render_template('movies.html', movies=movies, user_id=user_id)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run("127.0.0.1", port=3000, debug=True)
