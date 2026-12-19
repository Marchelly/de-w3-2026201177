
from sqlalchemy import create_engine, text

DATABASE_URL = "duckdb:///kinoteatr.duckdb"

engine = create_engine(DATABASE_URL)


def create_database():
    with open("schema.sql", "r", encoding="utf-8") as file:
        schema = file.read()

    statements = [
        statement.strip()
        for statement in schema.split(";")
        if statement.strip()
    ]

    with engine.begin() as connection:
        for statement in statements:
            connection.execute(text(statement))

    print("Database and tables created successfully!")


if __name__ == "__main__":
    create_database()
