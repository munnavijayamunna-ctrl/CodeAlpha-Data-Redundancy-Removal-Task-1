import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

duplicate_record = {
    "name": "Cloud Test User",
    "email": "cloudtest@example.com",
    "city": "Hyderabad"
}

try:
    response = supabase.table("records").insert(duplicate_record).execute()

    print("Duplicate test failed: Duplicate record was inserted.")

except Exception as error:
    print("Duplicate record rejected successfully!")
    print("Database message:", error)