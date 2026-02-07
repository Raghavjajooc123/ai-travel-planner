from ai_service import generate_itinerary
from database import init_db, SessionLocal, TripPlan
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel


class TravelRequest(BaseModel):
    city: str
    days: int
    food: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # allow requests from your local HTML file
    allow_credentials=True,
    allow_methods=["*"],      # allow POST, GET, OPTIONS, etc.
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def home():
    return {"message": "AI Travel Planner is running 🚀"}

@app.post("/plan")
def plan_trip(req: TravelRequest):
    db = SessionLocal()

    itinerary = generate_itinerary(req.city, req.days, req.food)

    trip = TripPlan(
        city=req.city,
        days=req.days,
        food=req.food,
        plan=itinerary
    )

    db.add(trip)
    db.commit()
    db.refresh(trip)

    return {
        "id": trip.id,
        "plan": itinerary
    }

@app.get("/plans")
def get_plans():
    db = SessionLocal()
    plans = db.query(TripPlan).all()

    return [
        {
            "id": p.id,
            "city": p.city,
            "days": p.days,
            "food": p.food
        }
        for p in plans
    ]

@app.get("/plans/{plan_id}")
def get_plan(plan_id: int):
    db = SessionLocal()
    plan = db.query(TripPlan).filter(TripPlan.id == plan_id).first()

    if not plan:
        return {"error": "Plan not found"}

    return {
        "id": plan.id,
        "city": plan.city,
        "days": plan.days,
        "food": plan.food,
        "plan": plan.plan
    }