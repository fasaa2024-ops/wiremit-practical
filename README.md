# Wiremit Graduate Trainee Practical

**Candidate Name:**  Nicola Chineka

## Overview
This project implements the Wiremit Transfers Service as requested in the take-home brief. It includes database schema creation, SQL queries, a Python API built with FastAPI, and automated tests.

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt

2.Initialize the Database:
Run the schema script to create the SQLite database, tables, and insert the sample data.
python db.py

3.Run the Unit Tests (Task 2 & Task 3):

# Test the fee calculation logic
python test_fees.py

# Test the API endpoints
python -m pytest test_api.py

4.Start the API Server:
uvicorn main:app --reload

The interactive Swagger API documentation will be available at http://127.0.0.1:8000/docs.

5.Run the Frontend:
While the API is running, simply open the index.html file in your web browser to interact with the web interface.

# Focus & Approach:

I chose to focus on the Web Frontend and the Backend API.

The brief mentioned to "play to your strengths." My primary strength is Web Frontend development, so I spent extra time building a functional, interactive user interface (index.html) that consumes the API. I wanted to demonstrate that I can not only build a robust backend, but also create a seamless user experience. Building the frontend also helped me verify that my CORS setup and API payloads were working exactly as intended.

# What I Completed
Task 1 (Database): Created a 3-table schema (customers, recipients, transfers) in schema.sql using SQLite (as permitted by the brief). Implemented primary keys, foreign keys, and CHECK constraints (e.g., enforcing the $10–$1000 amount limit). Wrote the required 3 SQL queries in queries.sql.

Task 2 (Fee Calculation): Fixed the Python function in fees.py. The original code incorrectly calculated a 30% fee; I corrected it to 3% with a minimum fee of $2.00. Added comprehensive unit tests in test_fees.py.

Task 3 (API): Built a fully functional FastAPI application in main.py. It includes all 5 required endpoints, database validation (checking if the customer/recipient exists), and proper HTTP status codes (400, 404, 409). Wrote automated tests in test_api.py covering success cases and invalid inputs.

Frontend (Bonus): Created a simple index.html interface that allows a user to submit a transfer and view existing transfers by Customer ID.