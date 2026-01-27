from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# ZMIANA: Pobieramy adres bazy ze zmiennych środowiskowych (ustawionych w docker-compose)
# Jeśli zmienna nie istnieje, używamy domyślnego adresu dla Dockera
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@db:5432/nbp_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()