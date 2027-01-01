
from supabase import create_client, ClientOptions
from app.config import supabase_url, supabase_publishable_key


def get_client(token: str | None = None):
    if token:
        options = ClientOptions(
            headers={"Authorization": f"Bearer {token}"}
        )
        return create_client(
            supabase_url,
            supabase_publishable_key,
            options=options
        )
    return create_client(supabase_url,supabase_publishable_key)
