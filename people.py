from sqlmodel import SQLModel, Field, select, Session, text
from car import Car
from databasemanager import DatabaseManager

class Person(SQLModel, table=True):
        __tablename__ = 'persons'
        id : int = Field(default=None, primary_key=True)
        name : str
        age : int
        email : str

def add_car_by_person(person:SQLModel, car: Car):
    person.cars.append(car)
    Car.owner_id = person.id
    return 'car has been added.'    
        
def get_cars_count(person:SQLModel):
    return len(DatabaseManager.get_by_column(table=Car, column=Car.owner_id, search=person.id))

def person__str__(person:SQLModel):
    return f'name: {person.name},\n id : {person.id},\n age: {person.age},\n email: {person.email},\n num_of_cars: {len(person.cars)}'


