from sqlmodel import SQLModel, create_engine

sqlfile_name = "database.db"
sqlite_url = f"sqlite:///{sqlfile_name}"
engine = create_engine(sqlite_url, echo=True)

def crear_tablas():
    SQLModel.metadata.create_all(engine)