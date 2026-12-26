from fastapi import HTTPException, Request
from app.integrations.supabase_client import get_client
from supabase import AuthError

"""
Varify the current user token and returns client and user
"""
def get_current_user(request: Request):
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(
            status_code=303,
            headers={"Location": "/auth/login"},
        )
    client = get_client()
    try:
        user_response = client.auth.get_user(token)
        user = user_response.user
        client.postgrest.auth(token)
        return client, user

    except AuthError:
        raise HTTPException(
            status_code=303,
            headers={"Location": "/auth/login"},
        )