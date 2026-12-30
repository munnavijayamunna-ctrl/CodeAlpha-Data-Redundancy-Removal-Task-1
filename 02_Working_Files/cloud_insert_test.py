import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

test_record = {
    "name": "Cloud Test User",
    "email": "cloudtest@example.com",
    "city": "Hyderabad"
}

try:
    response = supabase.table("records").insert(test_record).execute()

    print("Test record inserted successfully!")
    print("Inserted record:")
    print(response.data)

except Exception as error:
    print("Insert failed:")
    print(error)