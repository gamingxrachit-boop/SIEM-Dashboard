from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, scoped_session

# Database configuration
DATABASE_URL = 'sqlite:///siem_dashboard.db'  # Example for SQLite; change it as needed for your DB

# Create database engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Create a configured "Session" class
SessionFactory = sessionmaker(bind=engine)
Session = scoped_session(SessionFactory)

# Base class for model definitions
Base = declarative_base()

# Example of Base model setup
class BaseModel(Base):
    __abstract__ = True
    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)