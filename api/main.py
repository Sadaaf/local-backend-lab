"""FastAPI application for serving and managing the item catalog."""

import psycopg
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

app = FastAPI()
load_dotenv()


class Item(BaseModel):
    """Item model for API requests and responses."""

    id: int | None = None
    name: str
    price: int


items_db = [
    {"id": 1, "name": "Playstation 5", "price": 599},
    {"id": 2, "name": "RTX 2060", "price": 299},
    {"id": 3, "name": "2GB DDR5 RAM", "price": 6000},
]


@app.get("/health")
async def health():
    """Return the API health status."""
    return {"message": "Ok"}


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
async def add_items(item: Item):
    """Add a new item to the catalog and assign it an identifier."""
    run_sql("INSERT INTO items (name, price) VALUES (%s, %s)", (item.name, item.price))
    return run_sql("SELECT * FROM items")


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
