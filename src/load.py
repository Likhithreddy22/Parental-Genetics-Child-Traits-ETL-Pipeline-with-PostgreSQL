import pandas as pd
from sqlalchemy import create_engine

from dotenv import load_dotenv
import os

load_dotenv()
DB_URI = os.getenv("DB_URI")

def load_todb(df):
    engine = create_engine(DB_URI)
    df.to_sql('parental_data',engine,if_exists = 'replace',index=False)

def load_tocsv(df):
    df.to_csv('data/processed/cleaned_parental_genentics_and_child_traits_data.csv',index=False)

