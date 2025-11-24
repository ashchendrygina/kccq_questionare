"""
CLI tool to manage users in the database.
"""
import click
from pydantic import EmailStr

from app.db.session import SessionLocal
from app import crud, schemas


@click.group()
def users() -> None:
    """
    Manage users.
    """
    pass


@users.command()
def list() -> None:
    """
    List users.
    """
    db = SessionLocal()
    users = crud.user.get_multi(db)
    print("ID\tEmail\tAdmin?")
    for user in users:
        print(f"{user.id}\t{user.email}\t{user.is_superuser}")
    db.close()


@users.command()
@click.argument("email")
@click.argument("password")
def create(email: EmailStr, password: str) -> None:
    """
    Create a new user.
    """
    db = SessionLocal()
    user_in = schemas.UserCreate(
        email=email,
        password=password,
        is_superuser=True,
    )
    user = crud.user.create(db, obj_in=user_in)
    print(f"Created user {user.id}")
    db.close()


@users.command()
@click.argument("user_id", type=int)
def delete(user_id: int) -> None:
    """
    Delete a user.
    """
    db = SessionLocal()
    user = crud.user.get(db, id=user_id)
    if not user:
        print("User not found")
        return
    crud.user.remove(db, id=user_id)
    print(f"Deleted user {user_id}")
    db.close()


@users.command()
@click.argument("user_id", type=int)
@click.argument("password")
def reset_password(user_id: int, password: str) -> None:
    """
    Reset password for a user.
    """
    db = SessionLocal()
    user = crud.user.get(db, id=user_id)
    if not user:
        print("User not found")
        return
    user_in = schemas.UserUpdate(password=password)
    user = crud.user.update(db, db_obj=user, obj_in=user_in)
    print(f"Reset password for user {user_id}")
    db.close()


if __name__ == '__main__':
    users()
