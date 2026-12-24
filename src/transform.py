import pandas as pd
# from extract import extract_data_from_Api


def transform_data(data):
    hourly_data = data['hourly']
    try:
        df = pd.DataFrame(hourly_data)

        #convert the datatype of datetime 
        df['time'] = pd.to_datetime(df['time'])

        #check the null values
        null_values = df.isnull().sum()
        df = df.dropna()
        print(f"currently we have {null_values}")

        #check the duplicates and remove them
        duplicate_values = df.duplicated().sum()
        print(f'Currently we have the duplicates row:{duplicate_values}')
        df = df.drop_duplicates()

        #add one more column
        df['city'] = 'islamabad'

        #check the shape
        print(df.shape)
        return df
    except Exception as e:
        return e


# if __name__ == '__main__':
#     data = extract_data_from_Api()
#     df = transform_data(data=data)
    
#     print(df)