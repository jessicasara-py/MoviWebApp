
import os
from flask import Flask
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
    return "Welcome to MoviWeb App!"


# Users route
@app.route('/users')
def list_users():
    users = data_manager.get_users()
    return str(users)


# Run application
if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run("127.0.0.1", port=3000, debug=True)
