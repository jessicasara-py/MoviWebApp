# MoviWeb 🎬

MoviWeb is a movie management web application built with Python and Flask.

Users can create their own profiles, search for movies using the OMDb API, and manage their personal list of favorite movies.

## Features

- Create and manage users
- Search for movies using the OMDb API
- Add movies to personal favorites lists
- Display movie posters and movie information
- Update movie titles
- Remove movies from favorites
- Custom 404 error page
- Flash messages for user feedback
- Dark cinema-inspired design

## Technologies

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- SQLAlchemy
- OMDb API
- HTML and CSS

## Project Structure

```text
MoviWebApp/
│
├── app.py
├── data_manager.py
├── models.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── data/
│   └── movies.db
│
├── static/
│   └── style.css
│
└── templates/
    ├── base.html
    ├── index.html
    ├── movies.html
    └── 404.html
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd MoviWebApp
```

2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root directory:

```text
OMDB_API_KEY=your_omdb_api_key
SECRET_KEY=your_secret_key
```

Replace the placeholder values with your own credentials.

5. Create the database directory:

```bash
mkdir -p data
```

The SQLite database is created automatically when the application starts.

## Run the Application

Start the Flask application:

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:3000

## Environment Variables and Security

The application requires two environment variables:

- `OMDB_API_KEY`: Your personal API key from OMDb.
- `SECRET_KEY`: A private, randomly generated Flask secret key used for sessions and flash messages.

**Important:**

- Never commit your `.env` file to GitHub.
- Never share your API key or secret key publicly.
- The `.env` file must be included in `.gitignore`.
- The `data/` directory contains the local SQLite database and should not be committed to GitHub.

## Database

The application uses SQLite with Flask-SQLAlchemy.

The database file is stored locally at:

`data/movies.db`

It is created automatically when the application starts if it does not already exist.