from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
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
    return {"message": "Ok"}


@app.get("/items")
async def get_items(limit: int | None = None):
    if limit:
        return items_db[:limit]
    return items_db


@app.get("/items/{index}")
async def get_index_item(index: int):
    if index > len(items_db)-1 or index < 0:
        raise HTTPException(status_code=404, detail="not found")
    return items_db[index]


@app.post("/items")
async def add_items(item: Item):
    index = len(items_db)
    item.id = index + 1
    items_db.append(item)
    return items_db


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
