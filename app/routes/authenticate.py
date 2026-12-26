from fastapi import APIRouter
from pydantic import BaseModel
from app.integrations.supabase_client import get_client
from app.config import supabase_url, supabase_publishable_key, cookie_secure

router = APIRouter()

class RegisterRequest(BaseModel):
    email: str
    password: str

@router.post("/register")
def register(data: RegisterRequest):
    supabase_client = get_client()
    response = supabase_client.auth.sign_up({
        "email": data.email,
        "password": data.password,
    })
    return {"message": "Registration successful"}