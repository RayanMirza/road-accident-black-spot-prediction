from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from backend.app.routes.prediction_routes import router as prediction_router
from backend.app.routes.road_routes import router as road_router
from backend.app.routes.traffic_routes import router as traffic_router
from backend.app.routes.analytics_routes import router as analytics_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prediction_router)
app.include_router(road_router)
app.include_router(traffic_router)
app.include_router(analytics_router)


@app.get("/")
def home():
    return {
        "message": "Road Accident API is Running"
    }
