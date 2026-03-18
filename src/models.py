from sqlalchemy import create_engine, Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

# Database setup
engine = create_engine('sqlite:///db/monitor.db', echo=False)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)

class Question(Base):
    __tablename__ = 'questions'
    
    question_id = Column(String, primary_key=True)
    source = Column(String, nullable=False)  # reddit, twitter, stackoverflow
    url = Column(String, nullable=False)
    content = Column(String, nullable=False)
    draft_content = Column(String)
    status = Column(String, default='draft')  # draft, approved
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    def __repr__(self):
        return f"<Question(id={self.question_id}, source={self.source}, status={self.status})>"

# Create tables
Base.metadata.create_all(engine)

def get_db_session():
    """Get a database session"""
    return SessionLocal()