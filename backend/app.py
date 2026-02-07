from ai_service import generate_itinerary
from fastapi import FastAPI
from pydantic import BaseModel


class TravelRequest(BaseModel):
    city: str
    days: int
    food: str

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Travel Planner is running 🚀"}

@app.post("/plan")
def plan_trip(req: TravelRequest):
    itinerary = generate_itinerary(req.city, req.days, req.food)
    return {"itinerary": itinerary}