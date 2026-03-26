from sqlalchemy import Column, Integer, String
from app.database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    department = Column(String(100))
    phone = Column(String(15))
    email = Column(String(100), unique=True)
    address = Column(String(100))