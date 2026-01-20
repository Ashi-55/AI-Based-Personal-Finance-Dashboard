from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, crud, database, ai_engine

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Personal Finance Dashboard")

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/transactions/", response_model=schemas.Transaction)
def create_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    # Auto-categorize if not provided
    if not transaction.category or transaction.category == "Uncategorized":
        transaction.category = ai_engine.categorize_transaction(transaction.title)
    
    return crud.create_transaction(db=db, transaction=transaction)

@app.get("/transactions/", response_model=List[schemas.Transaction])
def read_transactions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    transactions = crud.get_transactions(db, skip=skip, limit=limit)
    return transactions

@app.get("/insights")
def get_insights(db: Session = Depends(get_db)):
    transactions = crud.get_transactions(db)
    return ai_engine.generate_insights(transactions)
