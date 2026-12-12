import os
from flask import Flask, render_template, request, redirect, url_for, flash
from data_manager import DataManager
from models import db, Movie
from dotenv import load_dotenv
import requests


load_dotenv()
OMDB_API_KEY = os.getenv('OMDB_API_KEY')


def search_movie(title):
    url = "https://www.omdbapi.com/"

    params = {
        "apikey": OMDB_API_KEY,
        "t": title
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print("Error connecting to OMDb API:", e)
        return None

    except ValueError as e:
        print("Error processing OMDb response:", e)
        return None


# Flask application
app = Flask(__name__)

app.secret_key = os.getenv('SECRET_KEY')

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


@app.route('/users/<int:user_id>/movies', methods=['POST'])
def add_movie(user_id):
    title = request.form.get('title')

    if title:
        movie_data = search_movie(title)

        if movie_data and movie_data.get('Response') == 'True':
            data_manager.add_movie(user_id, movie_data)
            flash('Movie successfully added!')
        elif movie_data:
            flash('Movie not found. Please try another title.')
        else:
            flash('Could not connect to the movie database. Please try again later.')
    else:
        flash('Please enter a movie title.')

    return redirect(url_for('user_movies', user_id=user_id))


@app.route('/users/<int:user_id>/movies/<int:movie_id>/delete', methods=['POST'])
def delete_movie(user_id, movie_id):
    data_manager.delete_movie(user_id, movie_id)

    return redirect(url_for('user_movies', user_id=user_id))


@app.route('/users/<int:user_id>/movies/<int:movie_id>/update', methods=['POST'])
def update_movie(user_id, movie_id):
    new_title = request.form.get('title')

    if new_title:
        data_manager.update_movie(user_id, movie_id, new_title)

    return redirect(url_for('user_movies', user_id=user_id))


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run("127.0.0.1", port=3000, debug=True)
