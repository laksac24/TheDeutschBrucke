from pydantic import BaseModel

class Slots(BaseModel):
    date: str
    startTime: str
    endTime: str
    meetingLink: str
    booked: bool = False
    bookedBy: str = None