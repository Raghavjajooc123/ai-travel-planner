from sqlalchemy import Column, Integer, String, Text, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import UniqueConstraint

DATABASE_URL = "sqlite:///./travel.db"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base = declarative_base()

class TripPlan(Base):
    __tablename__ = "trip_plans"
    
    __table_args__ = (
        UniqueConstraint("city", "days", "food", name="unique_trip"),
    )

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String)
    days = Column(Integer)
    food = Column(String)
    plan = Column(Text)

def init_db():
    Base.metadata.create_all(bind=engine)
