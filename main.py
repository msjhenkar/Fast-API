from fastapi import FastAPI
import json

app = FastAPI()

def load_data():
    with open('book-store.json', 'r') as f:
        data = json.load(f)
    return data

@app.get("/")
def hello():
    return{'message': 'Hello World'}

@app.get("/view")
def view():
    return{'message': 'View Page'}

@app.get("/books")
def view_books():
    data = load_data()
    return data
