from sqlmodel import SQLModel, Field, select, Session, text, create_engine
import csv
from people import Person
from car import Car
from databasemanager import DatabaseManager


class CSVManager:
    @staticmethod
    def export_persons_to_csv(table:SQLModel, filename):
        get_table = DatabaseManager.get_all(table=table)
        columns = [get_table[0].dict().keys()]
    
    @staticmethod
    def export_cars_to_csv(cars, filename):
        """Export cars list to CSV file"""
        # TODO: implement
        pass
    
    @staticmethod
    def import_persons_from_csv(filename):
        """Import persons from CSV file"""
        # TODO: implement and return list of Person objects
        pass
    
    @staticmethod
    def import_cars_from_csv(filename):
        """Import cars from CSV file"""
        # TODO: implement and return list of Car objects
        pass
    
    @staticmethod
    def export_full_report(db_manager, filename):
        """Export full report with persons and their cars"""
        # TODO: Create a CSV with columns: person_name, age, email, cars_count, car_brands
        pass


a = DatabaseManager()
get_table = a.get_all(table=Person)
print(get_table)
columns = list(get_table[0].dict().keys())
print(columns)