from fastapi import FastAPI
from database.connection import db_init


db_init()
app=FastAPI()


