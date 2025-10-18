from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel


# Initialize the FastAPI app
app = FastAPI()
# Define a data model using Pydantic
class Item(BaseModel):
    name: str
    price: float
    isOffer: Union[bool, None] = None

# Root endpoint — basic test route
@app.get("/")
async def root():
    return {"message": "Hello World"}
# GET endpoint — retrieves item info by item_id
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
# PUT endpoint — updates an item using the Item model
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}
