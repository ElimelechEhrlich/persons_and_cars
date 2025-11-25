from sqlmodel import SQLModel, Field, select, Session, text, create_engine

from car import Car


class DatabaseManager:
    def __init__(self):
        self.engine = create_engine("sqlite:///persons_and_cars.db")
    
    def create_table(self):
        SQLModel.metadata.create_all(self.engine)

    def insert_one(self, row_data: SQLModel):
        with Session(self.engine) as session:
            session.add(row_data)
            session.commit()
            session.refresh(row_data)
            print(f"Added in {row_data.__tablename__} object with id={row_data.id}")
            return row_data
    
    def get_all(self, table: SQLModel):
        with Session(self.engine) as session:
            statement = select(table)
            results = session.exec(statement).all()
        return results

    def get_by_id(self, table: SQLModel, id):
        with Session(self.engine) as session:
            statement = select(table).where(table.id == id)
            results = session.exec(statement).fetchall()
        return results
        
    def get_by_column(self, table: SQLModel, column, search):
        with Session(self.engine) as session:
            statement = select(table).where(table.column == search)
            results = session.exec(statement).fetchall()
        return [row for row in results]
    
    def update(self, table: SQLModel, column_name, new_value):
        with Session(self.engine) as session:
            statement = select(table).where(table.column_name == column_name)
            results = session.exec(statement).fetchall()
            row = results.one()
            row.column_name = new_value
            session.add(row)
            session.commit()
            session.refresh(row)
            print(f"Update {row.column_name} in id = {row.id}")            
            return
    
    def delete(self, table: SQLModel, column_name):
        with Session(self.engine) as session:
            statement = select(table).where(table.column_name == column_name)
            results = session.exec(statement).fetchall()
            row = results.one()
            session.delete(row)
            session.commit()
            print(f"Deleted row with id {row.id} from table {table.__tablename__}")          
            return
        
    def to_dict(obj: SQLModel):
        return obj.__dict__

