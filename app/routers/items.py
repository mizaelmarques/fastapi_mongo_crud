from fastapi import APIRouter, HTTPException
from app.database import db
from bson import ObjectId

router = APIRouter(prefix="/items", tags=["items"])

collection = db["items"]

def serialize_item(item):
    return {
        "id": str(item["_id"]),
        "name": item["name"],
        "description": item.get("description", "")
    }

@router.post("/")
def create_item(item: dict):
    new_item = {"name": item["name"], "description": item.get("description", "")}
    result = collection.insert_one(new_item)
    return {"id": str(result.inserted_id)}

@router.get("/")
def read_items():
    items = list(collection.find())
    return [serialize_item(item) for item in items]

@router.get("/{item_id}")
def read_item(item_id: str):
    item = collection.find_one({"_id": ObjectId(item_id)})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return serialize_item(item)

@router.put("/{item_id}")
def update_item(item_id: str, update_data: dict):
    result = collection.update_one({"_id": ObjectId(item_id)}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item updated successfully"}

@router.delete("/{item_id}")
def delete_item(item_id: str):
    result = collection.delete_one({"_id": ObjectId(item_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted successfully"}
