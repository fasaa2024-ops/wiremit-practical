from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware # <-- Add this
from pydantic import BaseModel

import sqlite3
from typing import Optional
from fees import calculate_fee

app = FastAPI(title="Wiremit Transfers API")
# Add CORS middleware to allow your frontend to talk to the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all origins (fine for local development)
    allow_credentials=True,
    allow_methods=["*"], # Allows all methods (GET, POST, PATCH, etc.)
    allow_headers=["*"],
)

# Helper function to connect to the database
def get_db():
    conn = sqlite3.connect('wiremit.db')
    # This allows us to access columns by name (e.g., row['status'] instead of row[0])
    conn.row_factory = sqlite3.Row 
    return conn

# Define the shape of the data coming into the POST request
class TransferCreate(BaseModel):
    customerId: int
    recipientId: int
    amount: float

# 1. GET /health
@app.get("/health")
def health_check():
    try:
        conn = get_db()
        conn.execute("SELECT 1")
        conn.close()
        return {"status": "ok"}
    except Exception:
        raise HTTPException(status_code=500, detail="Database connection failed")

# 2. POST /transfers
@app.post("/transfers", status_code=201)
def create_transfer(transfer: TransferCreate):
    # Validate Amount
    if transfer.amount < 10 or transfer.amount > 1000:
        raise HTTPException(status_code=400, detail="Amount must be between 10 and 1000")
    
    conn = get_db()
    cursor = conn.cursor()

    # Check if customer exists
    cursor.execute("SELECT id FROM customers WHERE id = ?", (transfer.customerId,))
    if not cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=400, detail="Customer does not exist")

    # Check if recipient exists AND belongs to this customer
    cursor.execute("SELECT id FROM recipients WHERE id = ? AND customer_id = ?", (transfer.recipientId, transfer.customerId))
    if not cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=400, detail="Recipient does not exist or does not belong to this customer")

    # Calculate fee and total
    fee = calculate_fee(transfer.amount)
    total = transfer.amount + fee

    # Insert into database
    cursor.execute("""
        INSERT INTO transfers (customer_id, recipient_id, amount, fee, total, status)
        VALUES (?, ?, ?, ?, ?, 'PENDING')
    """, (transfer.customerId, transfer.recipientId, transfer.amount, fee, total))
    
    transfer_id = cursor.lastrowid
    conn.commit()

    # Fetch the newly created transfer to return it
    cursor.execute("SELECT * FROM transfers WHERE id = ?", (transfer_id,))
    new_transfer = dict(cursor.fetchone())
    conn.close()

    return new_transfer

# 3. GET /transfers/{id}
@app.get("/transfers/{id}")
def get_transfer(id: int):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transfers WHERE id = ?", (id,))
    transfer = cursor.fetchone()
    conn.close()

    if not transfer:
        raise HTTPException(status_code=404, detail="Transfer not found")
    
    return dict(transfer)

# 4. PATCH /transfers/{id}/cancel
@app.patch("/transfers/{id}/cancel")
def cancel_transfer(id: int):
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT status FROM transfers WHERE id = ?", (id,))
    transfer = cursor.fetchone()
    
    if not transfer:
        conn.close()
        raise HTTPException(status_code=404, detail="Transfer not found")
        
    # Check if it's PENDING
    if transfer["status"] != "PENDING":
        conn.close()
        raise HTTPException(status_code=409, detail="Only PENDING transfers can be cancelled")

    cursor.execute("UPDATE transfers SET status = 'CANCELLED' WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    
    return {"message": "Transfer cancelled successfully", "id": id}

# 5. GET /customers/{id}/transfers
@app.get("/customers/{id}/transfers")
def get_customer_transfers(id: int, status: Optional[str] = None):
    conn = get_db()
    cursor = conn.cursor()
    
    query = "SELECT * FROM transfers WHERE customer_id = ?"
    params = [id]
    
    # Optional status filter
    if status:
        query += " AND status = ?"
        params.append(status.upper())
        
    query += " ORDER BY created_at DESC" # Newest first
    
    cursor.execute(query, params)
    transfers = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return transfers