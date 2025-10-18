from sqlalchemy.orm import Session
from sqlalchemy import text, select, func
from models import Book
from schemas import BookCreate, BookUpdate


# Basic CRUD

def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()


def get_books(db: Session, skip: int = 0, limit: int = 100, title_filter: str | None = None):
    q = db.query(Book)
    if title_filter:
        q = q.filter(Book.title.ilike(f"%{title_filter}%"))
    return q.offset(skip).limit(limit).all()


def create_book(db: Session, book_in: BookCreate):
    existing = db.query(Book).filter(Book.title == book_in.title).first()
    if existing or book_in.title == " ":
        raise ValueError("Book with this title already exists.")
    book = Book(title=book_in.title, description=book_in.description)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def update_book(db: Session, book: Book, updates: BookUpdate):
    if updates.title is not None:
        book.title = updates.title
    if updates.description is not None:
        book.description = updates.description
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def delete_book(db: Session, book: Book):
    db.delete(book)
    db.commit()


# Custom SQL example: count books with title containing substring
def count_books_with_title_substring(db: Session, substring: str) -> int:
    # Using a raw SQL fragment through SQLAlchemy's text() for demonstration
    sql = text("SELECT COUNT(*) as cnt FROM books WHERE title LIKE :pat")
    result = db.execute(sql, {"pat": f"%{substring}%"}).fetchone()
    return int(result[0]) if result is not None else 0


# Transaction example: create a book and update another in a single transaction
def create_and_update_transactional(db: Session, new_book: BookCreate, update_id: int, update_data: BookUpdate):
    """
    Demonstrates manual transaction handling. If any part fails, whole transaction is rolled back.
    """
    try:
        with db.begin(): # context manager creates a transaction
            book = Book(title=new_book.title, description=new_book.description)
            db.add(book)
            # flush to get book.id if needed but not commit yet
            db.flush()

            # possibly update an existing book
            target = db.query(Book).filter(Book.id == update_id).first()
            if not target:
                # raise to trigger rollback
                raise ValueError("Target to update not found")
            if update_data.title is not None:
                target.title = update_data.title
            if update_data.description is not None:
                target.description = update_data.description
                db.add(target)
                # transaction commits here if no exception
        db.refresh(book)
        return book
    except Exception:
        # caller can handle/log
        raise