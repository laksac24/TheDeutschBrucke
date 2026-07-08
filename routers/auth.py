from fastapi import APIRouter, HTTPException
from models.user import UserSignup, UserLogin
from database import user_collection

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/signup")
async def signup(user: UserSignup):
    existing_user = user_collection.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    
    result = user_collection.insert_one(
        {
            "name": user.name,
            "email": user.email,
            "phone": user.phone,
            "profession": user.profession,
            "current_german_language_level": user.current_german_language_level,
            "Course_interested": user.Course_interested,
            "purpose_of_learning": user.purpose_of_learning,
            "password": user.password,
            "role": "user"
        }
    )
    return {"message": "User created successfully."}

@router.post("/login")
async def login(user: UserLogin):
    existing_user = user_collection.find_one({"email": user.email})

    if not existing_user:
        raise HTTPException(
            status_code=404,
            detail="User does not exist"
        )

    if existing_user["password"] != user.password:
        raise HTTPException(
            status_code=401,
            detail="Incorrect password"
        )
    
    return {
        "message": "Login Successful",
        "name": existing_user["name"],
        "role": existing_user["role"]
    }