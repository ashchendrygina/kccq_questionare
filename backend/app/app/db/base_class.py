from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    id: int
    __name__: str
    __tablename__: str
