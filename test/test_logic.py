"""Unit test for a small business-logic function."""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base
import models
from crud import count_books_with_title_substring

# use an in-memory SQLite DB for unit tests
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


@pytest.fixture(scope="function")
def db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


def test_count_books_with_title_substring(db):
    """Test counting books whose titles contain a given substring."""
    # Insert some books
    b1 = models.Book(title="Alpha", description="first")
    b2 = models.Book(title="Alphabet", description="second")
    b3 = models.Book(title="Beta", description="third")
    db.add_all([b1, b2, b3])
    db.commit()

    # ✅ Now the assertions are inside the function
    assert count_books_with_title_substring(db, "Alph") == 2
    assert count_books_with_title_substring(db, "Beta") == 1
    assert count_books_with_title_substring(db, "Z") == 0