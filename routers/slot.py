from fastapi import APIRouter, HTTPException
from models.admin import Slots
from database import slot_collection
from bson import ObjectId

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

@router.post("/slots")
async def slots(slot: Slots):
    existing_slot = slot_collection.find_one({"date": slot.date, "startTime": slot.startTime})
    if existing_slot:
        raise HTTPException(status_code=400, detail="Slot already exists")
    
    slot_collection.insert_one({
        "date": slot.date,
        "startTime": slot.startTime,
        "endTime": slot.endTime,
        "meetingLink": slot.meetingLink,
        "booked": False,
        "bookedBy": None
    })

    return {"message": "Slot created successfully."}

@router.get("/slots")
async def get_slots():

    slots = list(slot_collection.find())

    for slot in slots:
        slot["_id"] = str(slot["_id"])

    return slots

@router.delete("/slots/{slot_id}")
async def delete_slot(slot_id: str):
    result = slot_collection.delete_one({"_id": ObjectId(slot_id)})

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Slot not found")

    return {"message": "Slot deleted successfully."}