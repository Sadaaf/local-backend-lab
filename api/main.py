"""FastAPI application for serving and managing the item catalog."""

import psycopg
import secrets
import os
import bcrypt
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, Field
from dotenv import load_dotenv

app = FastAPI()
load_dotenv()


class Item(BaseModel):
    """Item model for API requests and responses."""

    name: str = Field(min_length=2)
    price: int = Field(gt=0)


class User(BaseModel):
    name: str = Field(min_length=3)
    email: str = Field(pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    password: str


class UserCredentials(BaseModel):
    email: str = Field(pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    password: str


@app.get("/health")
async def health():
    """Return the API health status."""
    return {"message": "Ok"}


@app.get("/db-check")
def db_check():
    run_sql("SELECT 1")
    return {"status": "OK"}


def run_sql(sql, params=None):
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            if cur.description:
                return cur.fetchall()


@app.get("/items")
async def get_items(limit: int | None = None):
    """Return items, optionally limited to the requested number."""
    items = run_sql("SELECT * FROM items")
    if limit:
        return items[:limit]
    return items


@app.get("/items/{id}")
async def get_index_item(id: str):
    """Return the item with the given id or raise a not-found error."""
    item = run_sql("SELECT * FROM items WHERE id = (%s)", (id,))
    return item


@app.post("/items")
async def add_items(item: Item, x_token: str = Header(min_length=1, pattern=r"\S")):
    """Add a new item to the catalog and assign it an identifier."""
    if x_token:
        rows = run_sql("SELECT token FROM session")
        if x_token in [row[0] for row in rows]:
            run_sql(
                "INSERT INTO items (name, price) VALUES (%s, %s)",
                (item.name, item.price),
            )
            return run_sql("SELECT * FROM items")
    raise HTTPException(status_code=401, detail="Unauthorized")


@app.post("/register")
def create_new_user(user: User):
    hash = bcrypt.hashpw(user.password.encode("utf-8"), bcrypt.gensalt()).decode(
        "utf-8"
    )
    run_sql(
        "INSERT INTO users (name, email, password_hash, role) VALUES (%s, %s, %s, %s)",
        (user.name, user.email, hash, "user"),
    )
    return run_sql(
        "SELECT name, email, role FROM users WHERE email = %s", (user.email,)
    )


@app.post("/login")
def login(user: UserCredentials):
    rows = run_sql(
        "SELECT password_hash, id FROM users WHERE email = %s", (user.email,)
    )
    if rows:
        password_hash, user_id = rows[0]
        if password_hash and bcrypt.checkpw(
            user.password.encode("utf-8"),
            password_hash.encode("utf-8"),
        ):
            token = secrets.token_urlsafe()
            run_sql(
                "INSERT INTO session (token, user_id) VALUES (%s, %s)", (token, user_id)
            )
            return token
    raise HTTPException(status_code=401, detail="User credentials don't match")


# Tutorial Codes
# from enum import StrEnum
# from fastapi import FastAPI
# from pydantic import BaseModel


# class ModelName(StrEnum):
#     alexnet = "alexnet"
#     resnet = "resnet"
#     lenet = "lenet"


# app = FastAPI()


# @app.get("/")
# async def root():
#     return {"message": "hello world"}


# @app.get("/names/{name}")
# async def names(name: ModelName):
#     return {"message": name}


# @app.get("/file_path/{file_path:path}")
# async def read_file(file_path: str):
#     return {"file_path": file_path}


# fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


# @app.get("/items/")
# async def read_item(skip: int = 0, limit: int = 10):
#     return fake_items_db[skip : skip + limit]


# # Optional Parameter
# @app.get("/sandals/{sandal_name}")
# async def red_sandals(sandal_name: str, sandal_size: int | None = None):
#     return {"Sandal name is ": sandal_name, "Sandal_size": sandal_size}

# class Item(BaseModel):
#     id: str
#     name: str
#     price: float
#     description: str | None = None
#     tax: float | None = None

# # Request Body
# @app.post("/items/")
# async def add_item(item: Item):
#     return item
