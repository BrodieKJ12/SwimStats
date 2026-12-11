import mysql.connector
import os
from dotenv import load_dotenv

# Load database credentials from .env
load_dotenv()

def connect_mysql():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection

import mysql.connector
import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Load database credentials from .env
load_dotenv()


def connect_mysql():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


def connect_mongodb():
    client = MongoClient(os.getenv("MONGO_URI"))
    db = client[os.getenv("MONGO_DB_NAME")]

    return client, db
