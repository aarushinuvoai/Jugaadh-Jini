from sqlalchemy import Column, Integer, String
from .db import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(256), nullable=False)
    emailid = Column(String(256), unique=True, nullable=False, index=True)
    passwd = Column(String(512), nullable=False)  # stored raw (insecure)
    role = Column(String(64), nullable=False, default="patient")
