#database setup....URL in core/config.py


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core import DATABASE_URL

engine = create_engine(
    DATABASE_URL ,
    echo=True,
    pool_size=10,
    max_overflow=10,
    pool_recycle=1800,
    pool_pre_ping=True)#the connections will get recycled in each 30 minutes

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
