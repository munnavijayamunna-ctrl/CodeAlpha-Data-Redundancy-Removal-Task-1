import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

invalid_record = {
    "name": "Invalid User",
    "email": None,
    "city": "Hyderabad"
}

try:
    response = supabase.table("records").insert(invalid_record).execute()

    print("Invalid test failed: Record was inserted.")

except Exception as error:
    print("Invalid record rejected successfully!")
    print("Database message:", error)