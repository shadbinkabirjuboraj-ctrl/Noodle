from fastapi import APIRouter, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from app.integrations.supabase_client import get_client
from app.config import cookie_secure
from supabase import AuthError


router = APIRouter()
templates = Jinja2Templates(directory="app/templete")

"""
goes into the Login page
"""
@router.get("/login")
def login(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html")
"""
checks credentials for login
"""
@router.post("/login")
def login_user(request: Request, email : str = Form(), password : str = Form()):
    supabase_client = get_client()
    try:
        login_response = supabase_client.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        if login_response.session:
            access_token = login_response.session.access_token
            redirect_response = RedirectResponse(url="/modules", status_code=303)
            redirect_response.set_cookie(
                key="access_token",
                value=access_token,
                httponly=True,
                secure=cookie_secure,
                samesite="lax")
            return redirect_response

    except AuthError as e:
        print("Supabase login error:", repr(e))
        return templates.TemplateResponse(
            request=request,
            name="login.html",
            context={
                "error": "Login failed. Please check your email and password."
            },
            status_code=400
        )

"""
Access token destroyed for Logout
"""
@router.post("/logout")
def logout():
    response = RedirectResponse(url="/auth/login", status_code=303)
    response.delete_cookie(
        key="access_token",
        path="/"
    )
    return response

"""
goes into the sign up page
"""
@router.get("/signup")
def signup(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="signup.html")

"""
collects the details from the register button and validate it and return an response.
"""
@router.post("/register")
def register(request: Request, email: str = Form(), password: str = Form()):

    supabase_client = get_client()
    try:
        signup_response = supabase_client.auth.sign_up({
            "email": email,
            "password": password,
        })
        if signup_response.session:
            access_token = signup_response.session.access_token

            #directed to /modules page
            redirect_response = RedirectResponse(
                url="/modules",
                status_code=303
            )
            redirect_response.set_cookie(
                key="access_token",
                value=access_token,
                httponly=True,
                secure=cookie_secure,
                samesite="lax"
            )
            return redirect_response

        #directed to signup page if fails.
        return templates.TemplateResponse(
            request=request,
            name="signup.html",
            context={
                "message": "Registration successful. Please check your email to confirm your account."
            }
        )

    except AuthError as e:
        print("Supabase registration error:", repr(e))
        return templates.TemplateResponse(
            request=request,
            name="signup.html",
            context={
                "error": "Registration failed. Please check your details and try again."
            },
            status_code=400
        )
