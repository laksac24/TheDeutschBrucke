from pydantic import BaseModel

class DemoData(BaseModel):
    name: str
    phone: str
    email: str
    level: str
    goal: str
    slot_id: str


