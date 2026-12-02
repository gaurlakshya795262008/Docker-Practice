from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
def home():
    return JSONResponse(content={"message":"Welcome to the next Gen Innovative AI Company!"})

@app.get("/about")
def about():
    return JSONResponse(content={"message":"This is the autonomus agentic AI!"})

