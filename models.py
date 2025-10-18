from sqlalchemy import Column, Integer, String, Text, DateTime, func
from database import Base


class Book(Base):
    __tablename__ = "books"


    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, unique=True) # unique + non-null
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<Book(id={self.id} title={self.title!r})>"