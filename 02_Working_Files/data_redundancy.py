
import sqlite3
import csv
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "01_Input_Files" / "new_records_test.csv"
OUTPUT_DIR = BASE_DIR / "03_Output_Files"

OUTPUT_DIR.mkdir(exist_ok=True)

# Connect to database
DB_FILE = BASE_DIR / "data_records.db"
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# Create database table
cursor.execute("""
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    city TEXT NOT NULL
)
""")

conn.commit()

# Store processing results
results = []
unique_records = []
duplicate_records = []
review_records = []
invalid_records = []


def process_record(name, email, city):

    name = (name or "").strip()
    email = (email or "").strip().lower()
    city = (city or "").strip()

    # Check missing fields
    if not name or not email or not city:
        return "Invalid - Missing data"

    # Check exact duplicate using email
    cursor.execute(
        "SELECT * FROM records WHERE email = ?",
        (email,)
    )

    if cursor.fetchone():
        return "Duplicate"

    # Check possible duplicate using name and city
    cursor.execute("""
        SELECT * FROM records
        WHERE LOWER(name) = LOWER(?)
        AND LOWER(city) = LOWER(?)
    """, (name, city))

    if cursor.fetchone():
        return "Review Required - Possible Duplicate"

    # Add unique record
    cursor.execute(
        "INSERT INTO records (name, email, city) VALUES (?, ?, ?)",
        (name, email, city)
    )

    conn.commit()
    return "Unique - Added Successfully"


def save_report(filename, records):

    report_file = OUTPUT_DIR / filename

    with open(
        report_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["name", "email", "city", "status"]
        )

        writer.writeheader()
        writer.writerows(records)

    print("Report saved:", report_file.name)


try:

    if not INPUT_FILE.exists():
        raise FileNotFoundError(INPUT_FILE)

    # Read CSV file
    with open(
        INPUT_FILE,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file, skipinitialspace=True)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no header.")

        reader.fieldnames = [
            field.strip().lower() for field in reader.fieldnames
        ]

        required_columns = {"name", "email", "city"}

        if not required_columns.issubset(set(reader.fieldnames)):
            raise ValueError(
                "CSV must contain name, email and city columns."
            )

        for row in reader:

            name = row.get("name", "")
            email = row.get("email", "")
            city = row.get("city", "")

            status = process_record(name, email, city)

            record_data = {
                "name": name,
                "email": email,
                "city": city,
                "status": status
            }

            results.append(record_data)

            if status == "Unique - Added Successfully":
                unique_records.append(record_data)

            elif status == "Duplicate":
                duplicate_records.append(record_data)

            elif status == "Review Required - Possible Duplicate":
                review_records.append(record_data)

            else:
                invalid_records.append(record_data)

    # Save all reports
    save_report("processing_report.csv", results)
    save_report("unique_records.csv", unique_records)
    save_report("duplicate_records.csv", duplicate_records)
    save_report("review_records.csv", review_records)
    save_report("invalid_records.csv", invalid_records)

    # Display results
    print("\nDATA PROCESSING RESULTS")

    for record in results:
        print(record["name"], "-", record["status"])

    print("\nSUMMARY")
    print("Total records:", len(results))
    print("Unique records:", len(unique_records))
    print("Duplicate records:", len(duplicate_records))
    print("Review required:", len(review_records))
    print("Invalid records:", len(invalid_records))

    print("\nProcessing completed successfully!")

except FileNotFoundError:
    print("ERROR: Input CSV file not found!")

except ValueError as error:
    print("ERROR:", error)

finally:
    conn.close()
