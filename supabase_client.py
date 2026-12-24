from supabase import create_client, Client
from config import SUPABASE_PUBLISHABLE_KEY, SUPABASE_URL

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_PUBLISHABLE_KEY
)

print("Supabase client initialized successfully!")