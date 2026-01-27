from sqlalchemy import Column, Integer, String, Float, Date
from database import Base

class CurrencyRate(Base):
    __tablename__ = "rates"

    id = Column(Integer, primary_key=True, index=True)
    currency_code = Column(String, index=True)
    rate = Column(Float)
    rate_date = Column(Date)
    
    # Pola pomocnicze do filtrowania
    year = Column(Integer)
    quarter = Column(Integer)
    month = Column(Integer)
    day = Column(Integer)