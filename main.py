from fastapi import FastAPI   #type: ignore
from routers import student

app = FastAPI(  
    title="Student Portal",
    description="Student management API",
    version="1.0.0"
    )

app.include_router(student.router)
@app.get('/')
def application():
    return {'message':'starting from now'}


