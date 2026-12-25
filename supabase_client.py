from supabase import create_client, Client
from config import SUPABASE_PUBLISHABLE_KEY, SUPABASE_URL

def create_supabase_client() -> Client:
    """Create an independent Supabase client for a visitor."""

    return create_client(
        SUPABASE_URL,
        SUPABASE_PUBLISHABLE_KEY
    )
