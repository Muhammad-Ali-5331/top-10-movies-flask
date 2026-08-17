# Top 10 Movies

A Flask web app for curating your personal top 10 movies list. Search for films by name via the OMDb API, add them to a SQLite database, rate and review them, and display them as flipping movie cards ranked by rating.

---

## Features

- Search any movie by title using the OMDb API
- Store movies in SQLite with title, year, description, rating, ranking, review, and poster
- Homepage displays all movies as **flip cards** — front shows the poster and ranking, back shows rating, review, description, and action buttons
- Cards are ordered by rating (lowest to highest renders bottom-ranked first)
- Update a movie's rating and review at any time
- Delete movies from the list

---

## Pages

| Route | Template | Purpose |
|---|---|---|
| `GET /` | `index.html` | Homepage — movie card grid |
| `GET /add` | `add.html` | Search form — enter movie title |
| `POST /add` | `select.html` | Shows the matched movie from OMDb |
| `GET /update/<id>` | `edit.html` | Edit rating and review form |
| `POST /update/<id>` | — | Saves changes, redirects to home |
| `GET /delete/<id>` | — | Deletes movie, redirects to home |

---

## Project Structure

```
top-10-movies-flask/
├── main.py               # Flask app — routes, DB model, WTForms
├── static/
│   └── css/
│       └── styles.css    # Flip card layout, typography, button styles
└── templates/
    ├── index.html        # Movie card grid (flip on hover)
    ├── add.html          # Movie search form
    ├── select.html       # OMDb search result — confirm before adding
    ├── edit.html         # Rating and review edit form
```

---

## Data Model

```python
class Movie(db.Model):
    id          # Integer, primary key
    title       # String(250), unique
    year        # Integer
    description # String(500)
    rating      # Float
    ranking     # Integer
    review      # String(250)
    imageurl    # String(100) — poster URL
```

---

## Setup

### 1. Clone & install

```bash
git clone https://github.com/Muhammad-Ali-5331/top-10-movies-flask.git
cd top-10-movies-flask
pip install flask flask-bootstrap flask-sqlalchemy flask-wtf wtforms requests
```

### 2. Configure

Open `main.py` and replace the placeholder secret key:

```python
app.config['SECRET_KEY'] = 'replace-with-your-own-secret-key'
```

Generate a secure key:

```python
python -c "import secrets; print(secrets.token_hex())"
```

### 3. OMDb API key

The app uses the [OMDb API](https://www.omdbapi.com/) to fetch movie data. The key is currently hardcoded in `main.py`:

```python
data = get(f"https://www.omdbapi.com/?t={add_form.movie_name.data}&apikey=3ca8f512")
```

Get your own free key at [omdbapi.com](https://www.omdbapi.com/apikey.aspx) and move it to an environment variable:

```python
import os
apikey = os.environ.get("OMDB_API_KEY")
data = get(f"https://www.omdbapi.com/?t={add_form.movie_name.data}&apikey={apikey}")
```

### 4. Run

```bash
python main.py
```

App runs at `http://localhost:5000`. The SQLite database (`movies.db`) is created automatically on first run.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Web framework | Flask |
| Database ORM | Flask-SQLAlchemy (SQLite) |
| Forms | Flask-WTF + WTForms |
| UI components | Flask-Bootstrap |
| Movie data | OMDb API |

---

## Known Issues

- **`select.html` is incomplete** — it displays the matched movie title and release date but has no button to actually add it to the database. The add flow ends at this page without writing anything to SQLite.
- **`Movie.query.get(id)` is deprecated** in SQLAlchemy 2.x. Replace with `db.session.get(Movie, id)` to avoid warnings.
- **Ranking is not auto-calculated** — it's a required field in the model but nothing sets it automatically. You'd need to manually set `ranking` when inserting a movie, or derive it from the rating sort order.
