# Data Redundancy Removal System

## 1. Project Overview
This project identifies duplicate records, validates input data, and stores unique records in an SQLite database.

The main goal is to prevent duplicate entries and maintain accurate data.

## 2. Internship
**CodeAlpha – Cloud Computing Internship**

## 3. Technologies Used
- Python
- SQLite
- CSV
- Visual Studio Code

## 4. Project Features
- Reads data from CSV files.
- Validates name, email, and city fields.
- Detects duplicate email addresses.
- Identifies possible duplicates using name and city.
- Stores unique records in SQLite.
- Generates separate CSV reports.

## 5. Project Structure
- `01_Input_Files` – Input CSV files.
- `02_Working_Files` – Python source code.
- `03_Output_Files` – Generated reports.
- `04_Evidence` – Testing screenshots.
- `data_records.db` – SQLite database.

## 6. Testing Results

| Test Case | Result |
|---|---|
| Normal Input | PASS |
| Duplicate Input | PASS |
| Missing Data | PASS |

**Total Tests:** 3  
**Passed:** 3  
**Failed:** 0

## 7. How to Run

Open the project folder in VS Code and run:

```bash
python 02_Working_Files/data_redundancy.py
```

## 8. Current Implementation
The current prototype uses a local SQLite database. Cloud database integration and deployment are pending.

## 9. Author
Your Name