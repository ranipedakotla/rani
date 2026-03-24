from sqlalchemy import Column, Integer, String
from app.database import Base

class Staff(Base):
    __tablename__ = "staff"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    position = Column(String(100))
    phone = Column(String(15))
    email = Column(String(100), unique=True)