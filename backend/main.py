from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import CurrencyRate
from pydantic import BaseModel
from datetime import date
import requests
from fastapi.middleware.cors import CORSMiddleware

# Tworzenie tabel w bazie przy starcie
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Zezwolenie na komunikację z Frontendem (Angular)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Schematy Pydantic (do walidacji danych) ---
class RateSchema(BaseModel):
    currency_code: str
    rate: float
    rate_date: date
    year: int
    quarter: int
    month: int
    day: int

    class Config:
        orm_mode = True

# --- Endpointy ---

@app.get("/currencies", response_model=list[RateSchema])
def read_currencies(db: Session = Depends(get_db)):
    """Zwraca wszystkie zapisane kursy."""
    return db.query(CurrencyRate).all()

@app.get("/currencies/{query_date}", response_model=list[RateSchema])
def read_currencies_by_date(query_date: date, db: Session = Depends(get_db)):
    """Zwraca kursy z konkretnego dnia."""
    return db.query(CurrencyRate).filter(CurrencyRate.rate_date == query_date).all()

@app.post("/currencies/fetch")
def fetch_from_nbp(db: Session = Depends(get_db)):
    """Pobiera aktualne kursy z NBP (tabela A) i zapisuje do bazy."""
    url = "http://api.nbp.pl/api/exchangerates/tables/A/?format=json"
    response = requests.get(url)
    
    if response.status_code != 200:
        raise HTTPException(status_code=400, detail="Nie udało się pobrać danych z NBP")

    data = response.json()[0]
    effective_date = date.fromisoformat(data['effectiveDate'])
    
    # Obliczamy rok, kwartał, miesiąc, dzień
    year = effective_date.year
    month = effective_date.month
    day = effective_date.day
    quarter = (month - 1) // 3 + 1

    saved_count = 0
    for item in data['rates']:
        code = item['code']
        mid = item['mid']
        
        # Sprawdzamy czy już istnieje taki wpis, żeby nie dublować
        exists = db.query(CurrencyRate).filter(
            CurrencyRate.currency_code == code,
            CurrencyRate.rate_date == effective_date
        ).first()

        if not exists:
            new_rate = CurrencyRate(
                currency_code=code,
                rate=mid,
                rate_date=effective_date,
                year=year,
                quarter=quarter,
                month=month,
                day=day
            )
            db.add(new_rate)
            saved_count += 1
    
    db.commit()
    return {"message": f"Pobrano i zapisano {saved_count} kursów z dnia {effective_date}"}