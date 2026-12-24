from sqlalchemy import text
from src.database import engine
from src.extract import extract_data_from_Api
from src.transform import transform_data



def create_table():
    query = """
        CREATE TABLE IF NOT EXISTS weather_data(
        ID INT AUTO_INCREMENT PRIMARY KEY,
        Time TIMESTAMP NOT NULL,
        temperature_2m FLOAT,
        relative_humidity_2m FLOAT,
        wind_speed_10m FLOAT,
        city VARCHAR(100)
        );
    """
    with engine.begin() as connection:
        connection.execute(text(query))

    print("Weather table created successfully")


def load_data(df):
    df.to_sql(
        name="weather_data",
        con=engine,
        if_exists='append',
        index=False
    )
    print("Weather data loaded successfully")

if __name__ == "__main__":
    data=extract_data_from_Api()
    df = transform_data(data=data)
    load_data(df=df)