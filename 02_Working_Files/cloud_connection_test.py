import os
from dotenv import load_dotenv
from supabase import create_client

# Load credentials from .env file
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: Supabase credentials not found.")
else:
    try:
        supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

        response = supabase.table("records").select("*").limit(1).execute()

        print("Supabase connection successful!")
        print("Records table is accessible.")

    except Exception as error:
        print("Connection failed.")
        print("Error:", error)