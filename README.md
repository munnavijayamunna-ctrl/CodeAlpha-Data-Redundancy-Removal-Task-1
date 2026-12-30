# Data Redundancy Removal System

## 1. Project Overview

The Data Redundancy Removal System is a Python-based project developed to identify duplicate records, validate input data, and store unique records in a database.

The project includes both a local SQLite implementation and a cloud database integration using Supabase.

The main objective is to reduce duplicate data, maintain data accuracy, and improve data management.

## 2. Internship

**CodeAlpha – Cloud Computing Internship**

**Task 1: Data Redundancy Removal System**

## 3. Technologies Used

- Python
- SQLite
- Supabase Cloud Database
- CSV
- PostgreSQL
- Visual Studio Code
- Python Libraries: `supabase`, `python-dotenv`

## 4. Project Features

- Reads records from CSV files.
- Validates required fields such as name, email, and city.
- Detects duplicate email addresses.
- Identifies possible duplicates using name and city.
- Stores unique records in a database.
- Uses SQLite for local data storage.
- Integrates Supabase as a cloud database.
- Rejects duplicate email entries using database constraints.
- Rejects invalid records with missing required fields.
- Generates separate CSV reports for unique, duplicate, review, and invalid records.
- Uses environment variables to protect cloud credentials.

## 5. Project Structure

- `01_Input_Files` – Input CSV files.
- `02_Working_Files` – Python source code and test scripts.
- `03_Output_Files` – Generated CSV reports.
- `04_Evidence` – Testing screenshots.
- `data_records.db` – Local SQLite database.
- `.env` – Supabase credentials (not uploaded to GitHub).
- `.gitignore` – Files excluded from Git tracking.
- `README.md` – Project documentation.

## 6. Cloud Database Integration

This project uses **Supabase** as its cloud database.

A `records` table is created with the following fields:

- `id`
- `name`
- `email`
- `city`
- `created_at`

The email field has a UNIQUE constraint to prevent duplicate entries.

Python connects to Supabase using the Supabase URL and secret key stored in environment variables.

## 7. Testing Results

| Test Case | Result |
|---|---|
| Normal Input | PASS |
| Duplicate Input | PASS |
| Missing Data | PASS |
| Supabase Connection | PASS |
| Cloud Record Insertion | PASS |
| Cloud Duplicate Detection | PASS |
| Cloud Invalid Record Validation | PASS |

**Testing completed successfully for all listed test cases.**

## 8. Output Reports

The system generates the following reports:

- `unique_records.csv`
- `duplicate_records.csv`
- `review_records.csv`
- `invalid_records.csv`
- `processing_report.csv`

## 9. How to Run the Project

### Local SQLite Version

Run the following command:

```bash
python 02_Working_Files/data_redundancy.py
```

### Supabase Cloud Version

Install the required packages:

```bash
pip install supabase python-dotenv
```

Configure the Supabase URL and secret key in the `.env` file:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_secret_key
```

Run the cloud implementation:

```bash
python 02_Working_Files/cloud_data_redundancy.py
```

**Note:** Never upload the `.env` file or expose your Supabase secret key publicly.

## 10. Current Implementation

The project includes a working local SQLite prototype and a Python application integrated with the Supabase cloud database.

Cloud database connection, record insertion, duplicate detection, invalid record validation, and CSV report generation have been tested successfully.

This project demonstrates cloud database integration. It is not a publicly hosted web application.

## 11. Author

**Vijaya Munna**

GitHub: [munnavijayamunna-ctrl](https://github.com/munnavijayamunna-ctrl)