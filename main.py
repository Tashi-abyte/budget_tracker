from fastapi import FastAPI, Depends
from db_config import engine,get_db
import models,schemas
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware



models.Base.metadata.create_all(bind=engine)

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def read_root():
    return {"message": "Budget Tracker API is running!"}

@app.post("/trips/", response_model=schemas.Trip)
def create_trip(trip: schemas.TripCreate, db: Session = Depends(get_db)):
    db_trip = models.Trip(destination=trip.destination)
    db.add(db_trip)
    db.commit()
    db.refresh(db_trip)
    return db_trip


@app.post("/trips/{trip_id}/expense",response_model=schemas.Expense)
def add_expenses(trip_id:int, expense:schemas.ExpensesCreate, db:Session=Depends(get_db)):
    new_expenses=models.Expense(
        description=expense.description,
        amount=expense.amount,
        trip_id=trip_id
    )

    db.add(new_expenses)
    db.commit()
    db.refresh(new_expenses)
    return new_expenses

