from sqlmodel import SQLModel, Field, select, Session, text, create_engine
from people import Person
from car import Car
from databasemanager import DatabaseManager

if __name__ == '__main__':
    db = DatabaseManager()
    create_tables = db.create_table()