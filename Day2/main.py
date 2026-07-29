from fastapi import FastAPI

import json

app = FastAPI()

def data_loader():
  with open("patient.json", "r") as file:
    data = json.load(file)

  return data

@app.get("/")
def home():
  return {"message": "Patient Management System API is running!"}

@app.get("/patients")
def get_patients():

  data = data_loader()
  return data
