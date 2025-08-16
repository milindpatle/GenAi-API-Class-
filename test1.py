from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/milind/patle/xyz")
def add(a:int,b:int):
    return a+b

class subtractmodel(BaseModel):
    a:int
    b:int

def subtract(a:int,b:int):
    return a-b

def subtract_number(model: subtractmodel):
    return subtract(model.a,model.b)

print(add(2,5))