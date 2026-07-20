from fastapi import FastAPI
from  pydantic import BaseModel
app=FastAPI
class Student(BaseModel):
    name:str
    age:int
    sec:str
    dept:str
@app.post("/addstudent")
def addstudent(stu:Student):
    return {"message":"student and success","data":stu}
app=FastAPI()
@app.get("/getdata")
def getdata():
    return "get method called"

@app.post("/postdata")
def postdata():
    return "post method called"



