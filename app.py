from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from routers.demo import router as demo_router
from routers.auth import router as auth_router
from routers.slot import router as slots_router
load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
async def root():
    return {"message": "API is running"}

app.include_router(demo_router)
app.include_router(auth_router)
app.include_router(slots_router)