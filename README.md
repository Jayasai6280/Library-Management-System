
# Library Management System

## Project Description
A Python-based Library Management System that manages book records and performs basic library operations.

## Technologies Used
- Python
- Pandas
- NumPy
- SciPy
- Scikit-learn
- Pytest

## Features
1. Display all available books.
2. Search books by title.
3. Issue books.
4. Return books.
5. Analyze library inventory statistics.
6. Save updated book records.
7. Handle invalid inputs and errors.
8. Maintain error logs.

## Error Handling and Logging
The project uses try-except blocks to handle errors without unexpectedly stopping the application. The logging module records errors in `library_errors.log`.

## Input Validation
- Checks whether the CSV file exists.
- Checks required columns.
- Detects missing values.
- Checks that available copies are not negative.
- Handles invalid book IDs and user inputs.

## Project Files
- `books.csv` - Library book dataset.
- `library_management.py` - Main application.
- `test_library_management.py` - Automated tests.
- `library_errors.log` - Error log file.

## How to Run
Install the required libraries:

```bash
python -m pip install pandas numpy scipy scikit-learn pytest
```

Run the application:

```bash
python library_management.py
```

Run automated tests:

```bash
python -m pytest -v
```

## Design Notes
Pandas is used to manage book records. NumPy calculates inventory statistics, while SciPy and Scikit-learn are included for scientific and data processing operations. Error handling and logging help the application manage unexpected problems.

## Outcome
Successfully developed a Library Management System with book operations, inventory analysis, input validation, error handling, logging, and automated testing.
