from fastapi import FastAPI #type:ignore
from routers import user

app = FastAPI(title = "Studen-Portal-system",
                      description = "Backend service for handling user orders and payment callbacks",
                      version = '1.0',
                      license_info={
        "name": "MIT",
    },)
app.include_router(user.router , prefix = '/user',tags = ['User'])
