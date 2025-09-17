from fastapi import FastAPI, Path, Query, HTTPException
from typing import Optional
from pydantic import BaseModel
import uvicorn 

app = FastAPI()

class Item(BaseModel):
    name: str
    price: Optional[str] = None

class Updated_Item(BaseModel):
    name: Optional[str] = None
    price: Optional[str] = None

@app.get("/")
def home():
    return {"Data": "test"}

inventory = {
    1:{
        "name": "laptop",
        "price": "800"
    }
}

# Path parameters
@app.get("/inventory/{item_id}")
def get_item(item_id: int = Path(..., description="The ID of the item you want to retrieve", gt=0)):
    return inventory[item_id]

# Query parameters
@app.get("/get-by-name")
def get_item(*, name: str, price: Optional[int] = None):
    for item_id in inventory:
        if inventory[item_id].name == name:
            return inventory[item_id]
    return {"Data": "Not Found"}

# both path and query parameters
@app.get("/get_item/{item_id}")
def get_item(*, item_id: int = Path(..., description="The ID of the item you want to retrieve", gt=0), name: Optional[str] = None, price: Optional[int] = None):
    for item in inventory:
            if inventory[item_id].name == name:
                return inventory[item_id]
    return {"Data": "Not Found"}

# create item
@app.post("/create-item/{item_id}")
def create_item(item: Item, item_id: int):
    if item_id in inventory:
        return {"Error": "Item ID already exists"}
    inventory[item_id] = item
    return inventory[item_id]

#update item
@app.put("/update-item/{item_id}")
def update_item(item_id:int, item: Updated_Item):
    if item_id not in inventory:
        return HTTPException(status_code=404, detail="Item ID does not exist")
    if item.name is not None:
        inventory[item_id].name = item.name
    if item.price is not None:
        inventory[item_id].price = item.price
    return inventory[item_id]

#delete item
@app.delete("/delete-item")
def delete_item(item_id: int = Query(..., description="The ID of the item you want to delete", gt=0)):
    if item_id not in inventory:
        return {"Error": "Item ID does not exist"}
    del inventory[item_id]
    return {"Success": "Item deleted"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9000)