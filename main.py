from src.extract import extract_data_from_Api
from src.transform import transform_data 
from src.load import load_data
from src.database import engine



if __name__ == "__main__":
    data = extract_data_from_Api()
    df = transform_data(data=data)
    load_data(df=df)
    print('Pipeline run sucessfully.............')