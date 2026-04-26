from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

SQLALCHEMY_DATABASE_URL = "sqlite:///./sports_viewership.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class MatchRecord(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(String)
    team1 = Column(String)
    team2 = Column(String)
    importance = Column(String)
    is_weekend = Column(Integer)
    is_prime_time = Column(Integer)
    google_trends_score = Column(Float)
    social_media_score = Column(Float)
    player_popularity_score = Column(Float)
    streaming_viewership = Column(Float)
    tv_viewership = Column(Float)
    total_viewership = Column(Float)
    engagement_label = Column(String) # High, Medium, Low

def init_db():
    Base.metadata.create_all(bind=engine)
