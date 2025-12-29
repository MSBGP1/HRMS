#its the main file

from fastapi import FastAPI
from sqlalchemy import text

from app.database.db import engine, SessionLocal
from app.database import models
from app.routers import hr, employee

app = FastAPI()

# create tables
models.Base.metadata.create_all(bind=engine)

# include routers
app.include_router(hr.router)
app.include_router(employee.router)

@app.get("/db-check")
def db_check():
    db = SessionLocal()
    try:
        db.execute(text("SELECT 1"))
        return {"status": "Database Connected Successfully!"}
    finally:
        db.close()
