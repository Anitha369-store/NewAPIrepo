from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from bson import objectId



app = FastAPI(
      title="Student CRUD operations",
      description="Simple CRUD API using FastAPI and Mango",
      version="1.0"


)