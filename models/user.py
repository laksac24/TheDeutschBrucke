from pydantic import BaseModel
from typing import Optional

class UserSignup(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    profession: Optional[str] = None
    current_german_language_level: Optional[str] = None
    Course_interested: Optional[str] = None
    purpose_of_learning: Optional[str] = None
    password: Optional[str] = None

class UserLogin(BaseModel):
    email: str
    password: str

