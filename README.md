# Intelligent Book Recommendation System

Backend-only project: Python, Flask REST API, SQLAlchemy, SQLite and scikit-learn. There is no frontend, HTML, CSS, JavaScript client, dashboard or Streamlit application. API consumers use JSON.

## Architecture
- `app/routes`: thin HTTP handlers and JSON response contracts.
- `app/services`: database-oriented operations.
- `app/models.py`: Book, User and Rating ORM entities.
- `app/ml`: isolated preprocessing, TF-IDF content model, KNN collaborative model, hybrid scoring and evaluation.
- `artifacts/`: Joblib model files; models are trained explicitly, never per request.
- `datasets/`: clearly synthetic CSV demo data.
- `reports/`: JSON evaluation report.

## Algorithms
Content-based filtering combines title, author, genre and description, applies text normalization and TF-IDF (unigrams/bigrams), then cosine similarity. Collaborative filtering builds a user-item matrix and uses cosine KNN over users; recommendations exclude books already rated by that user. Hybrid scoring independently min-max normalizes available content and collaborative scores, then combines them at 60% and 40%. If a new user has no history, personalized recommendations fall back to popular items. Similar-book recommendations work for new books after a content model is retrained. Popular ranks by average rating and trending ranks by rating volume.

## Database
`books`, `users`, `ratings`. Rating is constrained to 1–5, one rating per user/book is enforced with a unique index, and relationships cascade rating deletion when a parent is removed.

## API
All responses use `{ "success": bool, "data": ..., "message": ... }` or `{ "success": false, "error": { "code": ..., "message": ... } }`.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/books?page=1&per_page=20&genre=...&q=...` | Paginated/filterable books |
| GET | `/api/books/<id>` | Book detail |
| POST | `/api/books` | Create book |
| PUT | `/api/books/<id>` | Partial update |
| DELETE | `/api/books/<id>` | Delete book |
| POST | `/api/ratings` | Create rating (`user_id`, `book_id`, `rating`) |
| GET | `/api/ratings/user/<user_id>` | User ratings |
| PUT | `/api/ratings/<id>` | Update rating (`rating`) |
| DELETE | `/api/ratings/<id>` | Delete rating |
| GET | `/api/users?page=1&per_page=20&q=...` | Paginated/filterable users; password hashes are excluded |
| GET | `/api/users/<id>` | User detail |
| GET | `/api/recommendations/similar/<book_id>` | Similar books |
| GET | `/api/recommendations/user/<user_id>` | Collaborative personalized; popular fallback |
| GET | `/api/recommendations/popular` | Highest average rated |
| GET | `/api/recommendations/trending` | Highest rating volume |
| GET | `/api/recommendations/hybrid/<user_id>` | 60/40 hybrid |
| POST | `/api/ml/train` | Explicitly train and persist models |
| GET | `/api/ml/status` | Artifact availability |
| GET | `/api/ml/metrics` | Last JSON evaluation report |
| GET | `/api/health` | Health check |

Example book JSON:
```json
{"title":"The Example","author":"A. Author","genre":"Fantasy","description":"A quest across an imagined world.","published_year":2020,"isbn":"9780000000000","publisher":"Demo Press"}
```
Example rating JSON:
```json
{"user_id":1,"book_id":1,"rating":4.5}
```

## Install and run (macOS)
```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```
Set `FLASK_APP=run.py` is already in `.env.example`. Initialize migrations once:
```bash
flask db init
flask db migrate -m "Initial database"
flask db upgrade
```
For a clean clone, seed and train:
```bash
python scripts/seed_database.py
python scripts/train_model.py
python run.py
```
API base URL: `http://127.0.0.1:5000/api`. Test with `curl http://127.0.0.1:5000/api/books`.

For an ephemeral/local setup without migration history, `python scripts/seed_database.py` calls `db.create_all()`; the recommended schema workflow remains Flask-Migrate. Do not run `flask db init` more than once.

## Dataset

- `books.csv`: 100 varied books with title, author, genre, description, publication year, ISBN and publisher.
- `users.csv`: 10 demo users.
- `ratings.csv`: 300 synthetic ratings. The seed script currently generates a deterministic random sample directly into SQLite; the CSV is provided as a reproducible dataset export.

## Evaluation and leakage notes
Training persists TF-IDF and KNN artifacts. The evaluation report includes an 80/20 rating-row holdout baseline for RMSE/MAE. The baseline is fit only on training rows. Ranking metrics are implemented as reusable functions; the report leaves them null until a relevance threshold and per-user ranking evaluation protocol are explicitly configured, rather than presenting misleading values. For rigorous offline ranking evaluation, split interactions per user by time and ensure the held-out interactions are excluded from both user-item matrices and candidate histories. This compact demo uses a random row split for the rating-prediction baseline, not a production-grade temporal recommender benchmark.

## Testing
```bash
pytest -v
```
Tests cover CRUD, validation, duplicate ratings, recommender algorithms, hybrid scoring, metrics, artifact persistence and report creation.

## Troubleshooting
- Port 5000 busy: change the port in `run.py` or stop the process using it.
- SQLite locked: stop concurrent writers and retry.
- Missing artifacts: call `POST /api/ml/train` or run `python scripts/train_model.py`.
- Migration directory already exists: do not rerun `flask db init`; use `flask db migrate` and `flask db upgrade`.
- Import errors: activate `.venv` and install `requirements.txt`.
