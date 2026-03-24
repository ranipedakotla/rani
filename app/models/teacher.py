from sqlalchemy import Column, Integer, String
from app.database import Base

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    subject = Column(String(100))
    phone = Column(String(15))
    email = Column(String(100), unique=True)
    qualification = Column(String(100))
    years_of_experience = Column(Integer)