
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_PUBLISHABLE_KEY = os.getenv('SUPABASE_PUBLISHABLE_KEY')
ALPEN_STORAGE_SECRET = os.getenv('ALPEN_STORAGE_SECRET')


required_variables = {
    'GEMINI_API_KEY': GEMINI_API_KEY,
    'SUPABASE_URL': SUPABASE_URL,
    'SUPABASE_PUBLISHABLE_KEY': SUPABASE_PUBLISHABLE_KEY,
    'ALPEN_STORAGE_SECRET': ALPEN_STORAGE_SECRET,
}

missing_variables = [
    name for name, value in required_variables.items()
    if not value
]

if missing_variables:
    raise ValueError(
        f"Missing environment variables: {', '.join(missing_variables)}"
    )
