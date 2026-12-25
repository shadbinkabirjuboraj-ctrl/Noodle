from supabase import create_client
from app.config import supabase_url,supabase_publishable_key,cookie_secure

def get_client():
    supabase_client = create_client(supabase_url, supabase_publishable_key)
    return supabase_client