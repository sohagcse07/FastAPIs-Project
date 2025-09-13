from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create a FastAPI application
app = FastAPI()

# In-memory database
items = []

# Pydantic model for request body
class Item(BaseModel):
    name: str

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

# Create Item
@app.post("/items")
def create_item(item: Item):
    items.append(item.name)
    return {"msg": "Item created", "items": items}

# Read Item by ID
@app.get("/items/{item_id}")
def get_item(item_id: int) -> str:
    if 0 <= item_id < len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail="Item not found")

# Update Item by ID
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if 0 <= item_id < len(items):
        items[item_id] = item.name
        return {"msg": "Item updated", "items": items}
    else:
        raise HTTPException(status_code=404, detail="Item not found")

# Delete Item by ID
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if 0 <= item_id < len(items):
        deleted_item = items.pop(item_id)
        return {"msg": f"Item '{deleted_item}' deleted", "items": items}
    else:
        raise HTTPException(status_code=404, detail="Item not found")
