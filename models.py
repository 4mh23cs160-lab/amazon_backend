from db import Base
from sqlalchemy import Column, Integer, String, Boolean

class user(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    phone = Column(String)
    name = Column(String)
    isprime = Column(Boolean)
    address = Column(String)