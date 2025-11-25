from sqlmodel import SQLModel, Field, select, Session, text, create_engine
from datetime import date

class Car(SQLModel, table=True):
    __tablename__ = 'cars'
    id : int = Field(default=None, primary_key=True)
    brand : str
    model :str
    year :int
    color :str
    owner_id : int = Field(default=None, foreign_key='persons.id')

def get_cat_age(car:Car):
    today = date.today()
    return f'Age of the car is: {(today.year)-car.year} years.'

def car__str__(car:SQLModel):
    return f'id: {car.id},\n brand : {car.brand},\n model: {car.model},\n year: {car.year},\n color: {car.color},\n owner id: {car.owner_id}'




