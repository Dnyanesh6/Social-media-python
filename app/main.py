# main.py
from fastapi import Body, FastAPI, HTTPException, Response, status, Depends
from dotenv import load_dotenv
import time
from sqlalchemy.orm import Session
import os
import psycopg
from psycopg.rows import dict_row

from app.routers import auth
from  . import models, schemas
from .database import engine, get_db
from .utils import hash
from . routers import post, user


models.Base.metadata.create_all(bind=engine)  # Create the tables in the database
load_dotenv()  # Load environment variables from .env file
DATABASE_URL = os.getenv("DATABASE_URL")

# order of the decorators matters, the first one will be executed first
app = FastAPI()  

while True:
    try:
        connection = psycopg.connect(DATABASE_URL, row_factory=dict_row)
        cursor = connection.cursor()
        print("Database connection was successful!")
        break
    except Exception as error:
        print("Database connection failed!")
        print("Error:", error)
        time.sleep(2)  # Wait for 2 seconds before retrying

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Hello to my FastAPI application!"}



