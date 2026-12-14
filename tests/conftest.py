import pytest
from app import create_app
from app.extensions import db
class TestConfig:
    TESTING=True
    SECRET_KEY="test"
    SQLALCHEMY_DATABASE_URI="sqlite://"
    SQLALCHEMY_TRACK_MODIFICATIONS=False
    ARTIFACT_DIR="/tmp/bookrec-test-artifacts"
    REPORT_DIR="/tmp/bookrec-test-reports"
    LOG_LEVEL="ERROR"
@pytest.fixture()
def app():
    app=create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove(); db.drop_all()
@pytest.fixture()
def client(app): return app.test_client()
@pytest.fixture()
def sample(app):
    from app.models import Book,User,Rating
    with app.app_context():
        b1=Book(title="Space Journey",author="A Writer",genre="Science Fiction",description="A journey through distant galaxies.")
        b2=Book(title="Galaxy Explorer",author="B Writer",genre="Science Fiction",description="Explorers travel among stars and galaxies.")
        b3=Book(title="Garden Stories",author="C Writer",genre="Fiction",description="A family discovers a secret garden.")
        u1=User(username="reader1",email="r1@example.com");u1.set_password("password123")
        u2=User(username="reader2",email="r2@example.com");u2.set_password("password123")
        db.session.add_all([b1,b2,b3,u1,u2]);db.session.flush()
        db.session.add_all([Rating(user_id=u1.id,book_id=b1.id,rating=5),Rating(user_id=u2.id,book_id=b1.id,rating=4),Rating(user_id=u2.id,book_id=b2.id,rating=5)])
        db.session.commit()
        return {"book":b1.id,"other":b2.id,"user":u1.id,"user2":u2.id}
