from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Resume(Base):
    __tablename__ = 'resumes'

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    email = Column(String(100))
    phone = Column(String(20))
    summary = Column(Text)
    experience = Column(Text)  # Store as JSON string
    education = Column(Text)    # Store as JSON string
    skills = Column(Text)       # Store as JSON string
