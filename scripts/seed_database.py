import csv, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app import create_app
from app.extensions import db
from app.models import Book, User, Rating
from app.utils.book_descriptions import generate_description

def seed():
    app=create_app()
    with app.app_context():
        db.create_all()
        if Book.query.count() or User.query.count() or Rating.query.count():
            print("Database already contains data; seed skipped to avoid duplicates."); return
        with open("datasets/books.csv",newline="",encoding="utf-8") as f:
            for index, row in enumerate(csv.DictReader(f)):
                row["published_year"]=int(row["published_year"])
                row["description"]=generate_description(row["title"], row["genre"], index)
                db.session.add(Book(**row))
        with open("datasets/users.csv",newline="",encoding="utf-8") as f:
            for row in csv.DictReader(f):
                u=User(username=row["username"],email=row["email"]); u.set_password("DemoPass123!"); db.session.add(u)
        db.session.flush()
        with open("datasets/ratings.csv",newline="",encoding="utf-8") as f:
            for row in csv.DictReader(f):
                db.session.add(Rating(user_id=int(row["user_id"]),book_id=int(row["book_id"]),rating=float(row["rating"])))
        db.session.commit()
        print(f"Seeded {Book.query.count()} books, {User.query.count()} users and {Rating.query.count()} ratings.")
if __name__=="__main__": seed()
