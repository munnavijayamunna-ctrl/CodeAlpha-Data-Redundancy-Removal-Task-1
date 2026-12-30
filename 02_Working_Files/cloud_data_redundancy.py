
import os
import csv
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "01_Input_Files" / "new_records.csv"
OUTPUT_DIR = BASE_DIR / "03_Output_Files"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load Supabase credentials
load_dotenv(BASE_DIR / ".env")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase credentials are missing in .env file")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Processing categories
unique_records = []
duplicate_records = []
review_records = []
invalid_records = []

seen_emails = set()

# Read input CSV
if not INPUT_FILE.exists():
    raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file, skipinitialspace=True)

    for row in reader:
        # Normalize column names and values
        record = {
            str(key).strip().lower(): (value or "").strip()
            for key, value in row.items()
            if key is not None
        }

        name = record.get("name", "")
        email = record.get("email", "").lower()
        city = record.get("city", "")

        # Validate required fields
        if not name or not email or not city:
            invalid_records.append({
                **record,
                "reason": "Missing required name, email, or city"
            })
            continue

        # Check duplicate email inside the input file
        if email in seen_emails:
            duplicate_records.append({
                **record,
                "reason": "Duplicate email in input file"
            })
            continue

        seen_emails.add(email)

        # Check email in Supabase database
        existing = (
            supabase.table("records")
            .select("id,name,email,city")
            .eq("email", email)
            .execute()
        )

        if existing.data:
            duplicate_records.append({
                **record,
                "reason": "Email already exists in Supabase"
            })
            continue

        # Check possible duplicate by name and city
        possible = (
            supabase.table("records")
            .select("id,name,email,city")
            .ilike("name", name)
            .ilike("city", city)
            .execute()
        )

        if possible.data:
            review_records.append({
                **record,
                "reason": "Possible duplicate: same name and city"
            })
            continue

        # Insert unique record into Supabase
        result = (
            supabase.table("records")
            .insert({
                "name": name,
                "email": email,
                "city": city
            })
            .execute()
        )

        unique_records.append(result.data[0])

# Save CSV reports
def save_report(filename, records):
    if not records:
        return

    fieldnames = sorted(set().union(*(record.keys() for record in records)))

    with open(OUTPUT_DIR / filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)


save_report("unique_records.csv", unique_records)
save_report("duplicate_records.csv", duplicate_records)
save_report("review_records.csv", review_records)
save_report("invalid_records.csv", invalid_records)

# Processing summary
total = (
    len(unique_records)
    + len(duplicate_records)
    + len(review_records)
    + len(invalid_records)
)

summary = [
    {"metric": "Total Records", "count": total},
    {"metric": "Unique Records Inserted", "count": len(unique_records)},
    {"metric": "Duplicate Records", "count": len(duplicate_records)},
    {"metric": "Review Required", "count": len(review_records)},
    {"metric": "Invalid Records", "count": len(invalid_records)}
]

save_report("processing_report.csv", summary)

print("\nCLOUD DATA REDUNDANCY PROCESSING COMPLETED")
print("-----------------------------------------")
print("Total Records:", total)
print("Unique Records Inserted:", len(unique_records))
print("Duplicate Records:", len(duplicate_records))
print("Review Required:", len(review_records))
print("Invalid Records:", len(invalid_records))
print("\nReports saved in 03_Output_Files folder.")
