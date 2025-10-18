from fastapi import APIRouter, HTTPException, Depends, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional
from database import SessionLocal, engine
import models
from schemas import BookCreate, BookOut, BookUpdate
import crud

# Ensure tables exist (for simple demo)
models.Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/items", tags=["items"])

# simple dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=BookOut, status_code=status.HTTP_201_CREATED)
def create_book(book_in: BookCreate, db: Session = Depends(get_db)):
    try:
        created = crud.create_book(db, book_in)
        return created
    except Exception as e:
        # likely a uniqueness violation; map to 400
        raise HTTPException(status_code=400, detail=str(e))
    

@router.get("/", response_model=List[BookOut])
def list_books(skip: int = 0, limit: int = 20, title: Optional[str] = Query(None), db: Session = Depends(get_db)):
    return crud.get_books(db, skip=skip, limit=limit, title_filter=title)


@router.get("/{book_id}", response_model=BookOut)
def read_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.put("/{book_id}", response_model=BookOut)
def update_book(book_id: int, updates: BookUpdate, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return crud.update_book(db, book, updates)


@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail="Book not found")
    crud.delete_book(db, book)
    return {"masssage": "Book delete !", "status": status.HTTP_200_OK}


@router.get('/_count_by_title_substring')
def count_title_substring(substring: str, db: Session = Depends(get_db)):
    """Endpoint demonstrating the custom SQL query."""
    cnt = crud.count_books_with_title_substring(db, substring)
    return {"substring": substring, "count": cnt}