from sqlalchemy import create_engine
from config import DATABASE_URL

engine = create_engine(DATABASE_URL)

with engine.connect():
    print("Successfully connected to PostGIS!")