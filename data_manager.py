from models import db, User, Movie


class DataManager:

    # Create User
    def create_user(self, name):
        new_user = User(name=name)

        db.session.add(new_user)
        db.session.commit()

        return new_user

    # Get all Users
    def get_users(self):
        return User.query.all()

    # Get Movies of a User
    def get_movies(self, user_id):
        user = User.query.get(user_id)

        if user:
            return user.favorite_movies

        return []

    # Add Movie to User Favorites
    def add_movie(self, user_id, movie_data):
        user = User.query.get(user_id)

        if not user:
            return None

        new_movie = Movie(
            name=movie_data['Title'],
            director=movie_data['Director'],
            year=int(movie_data['Year'][:4]),
            poster_url=movie_data['Poster']
        )

        db.session.add(new_movie)
        user.favorite_movies.append(new_movie)
        db.session.commit()

        return new_movie

    # Update Movie
    def update_movie(self, user_id, movie_id, new_title):
        user = User.query.get(user_id)
        movie = Movie.query.get(movie_id)

        if user and movie and movie in user.favorite_movies:
            movie.name = new_title
            db.session.commit()

    # Remove Movie from User Favorites
    def delete_movie(self, user_id, movie_id):
        user = User.query.get(user_id)
        movie = Movie.query.get(movie_id)

        if user and movie and movie in user.favorite_movies:
            user.favorite_movies.remove(movie)
            db.session.commit()
