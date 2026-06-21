from sqlalchemy import Column,Integer,String,Float,ForeignKey
from db_config import Base
from sqlalchemy.orm import relationship


class Trip(Base):
    __tablename__="trips"
    id=Column(Integer,primary_key=True,index=True)
    destination=Column(String)
    expenses=relationship("Expense",back_populates="trip")

class Expense(Base):
    __tablename__="Expenses"
    id=Column(Integer,primary_key=True, index=True)
    description=Column(String)
    amount=Column(Float)
    trip_id=Column(Integer,ForeignKey("trips.id"))
    trip=relationship("Trip",back_populates="expenses")