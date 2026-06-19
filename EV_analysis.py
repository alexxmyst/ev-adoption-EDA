import os
import pandas as pd
import sqlalchemy
from dotenv import load_dotenv

#loading and fetching .env files

load_dotenv()

user = os.getenv('DB_USER')
password = os.getenv('DB_PASSWORD')
host = os.getenv('DB_HOST')
port = os.getenv('DB_PORT')
db_name = os.getenv('DB_NAME')

#creating a connection string

db_url = f"postgresql://{user}:{password}@{host}:{port}/{db_name}"
engine = sqlalchemy.create_engine(db_url)
connection = engine.connect()

#loading csv data 

df = pd.read_csv(r"C:\Users\aleks\Desktop\EN_analysis_project\global_ev_adoption_behavior_2026.csv")


df.fillna({"charging_station_accessibility": df["charging_station_accessibility"].mean(), "education level": "no information"})

#df.to_sql("ev_data_raw", con=engine, if_exists="replace", index=False)

# data cleaning and preprocessing

instruction = text("select * from ev_data_raw where education_level is null")
#result = connection.execute(instruction)

#print(result.rowcount())

