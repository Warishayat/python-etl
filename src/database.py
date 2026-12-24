from sqlalchemy import create_engine,text
import os
from dotenv import load_dotenv


load_dotenv()


# DATABASE_URI = os.getenv("DATABASE_URI")


engine = create_engine('postgresql+psycopg2://keey you own name password@localhost:5432/python_etl')

def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("Select 1"))
            print("Database connected successfully")
            print(result.fetchone())
    except Exception as e:
        print(f"Database has some error :{e}")


if __name__ == "__main__":
    test_connection()
