from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import pandas as pd
import pickle
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.database import SessionLocal, MatchRecord, init_db
from models.trainer import ViewershipModel

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("d:/Simple projects/View Analysis/api_logs.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("sports-viewership")

app = FastAPI(title="Sports Viewership Intelligence System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

@app.get("/")
def read_root():
    return FileResponse("d:/Simple projects/View Analysis/frontend/index.html")
MODEL_REG_PATH = "d:/Simple projects/View Analysis/models/saved/viewership_regressor.pkl"
MODEL_CLF_PATH = "d:/Simple projects/View Analysis/models/saved/engagement_classifier.pkl"

regressor = None
classifier = None

def load_models():
    global regressor, classifier
    if os.path.exists(MODEL_REG_PATH) and os.path.exists(MODEL_CLF_PATH):
        with open(MODEL_REG_PATH, 'rb') as f:
            regressor = pickle.load(f)
        with open(MODEL_CLF_PATH, 'rb') as f:
            classifier = pickle.load(f)
        print("Models loaded successfully.")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def startup_event():
    init_db()
    load_models()

@app.post("/predict-viewership")
def predict_viewership(match_data: dict):
    if not regressor or not classifier:
        raise HTTPException(status_code=500, detail="Models not loaded")

    try:
        importance_map = {'League': 0, 'Playoffs': 1, 'Final': 2}
        X = pd.DataFrame([{
            'is_weekend': int(match_data.get('is_weekend', 0)),
            'is_prime_time': int(match_data.get('is_prime_time', 0)),
            'google_trends_score': float(match_data.get('google_trends_score', 50)),
            'social_media_score': float(match_data.get('social_media_score', 50)),
            'player_popularity_score': float(match_data.get('player_popularity_score', 50)),
            'importance_score': importance_map.get(match_data.get('importance', 'League'), 0)
        }])

        viewership = regressor.predict(X)[0]
        engagement = classifier.predict(X)[0]

        return {
            "predicted_viewership_million": round(viewership, 2),
            "engagement_level": engagement,
            "streaming_estimate": round(viewership * 0.68, 2), # Heuristic based on trends
            "tv_estimate": round(viewership * 0.32, 2)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/match-insights")
def get_match_insights(match_id: int, db: Session = Depends(get_db)):
    match = db.query(MatchRecord).filter(MatchRecord.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")

    insights = []
    if match.importance in ['Playoffs', 'Final']:
        insights.append(f"High-stakes {match.importance} match drives peak engagement.")

    if match.is_prime_time:
        insights.append("Prime-time slot maximizes casual viewer retention.")

    if match.google_trends_score > 70:
        insights.append("Strong search intent indicates high pre-match hype.")

    if match.streaming_viewership > match.tv_viewership:
        insights.append("Streaming dominance observed, likely due to mobile accessibility and interactive features.")

    return {
        "match_info": f"{match.team1} vs {match.team2}",
        "insights": insights,
        "metrics": {
            "total": match.total_viewership,
            "streaming": match.streaming_viewership,
            "tv": match.tv_viewership
        }
    }

@app.get("/trend-analysis")
def get_trend_analysis(db: Session = Depends(get_db)):
    matches = db.query(MatchRecord).all()
    df = pd.DataFrame([m.__dict__ for m in matches])

    if df.empty:
        return {"error": "No data available"}

    avg_streaming = df['streaming_viewership'].mean()
    avg_tv = df['tv_viewership'].mean()

    df['rolling_streaming'] = df['streaming_viewership'].rolling(window=5).mean()

    return {
        "summary": {
            "avg_streaming": round(avg_streaming, 2),
            "avg_tv": round(avg_tv, 2),
            "streaming_share": round((avg_streaming / (avg_streaming + avg_tv)) * 100, 1)
        },
        "time_series": df[['date', 'streaming_viewership', 'tv_viewership', 'total_viewership']].to_dict(orient='records')
    }

@app.get("/seed-data")
def seed_data(db: Session = Depends(get_db)):

    csv_path = 'd:/Simple projects/View Analysis/data/match_data.csv'
    if not os.path.exists(csv_path):
        return {"error": "CSV file not found. Run generator first."}

    df = pd.read_csv(csv_path)

    db.query(MatchRecord).delete()

    for _, row in df.iterrows():

        engagement = 'Medium'
        if row['total_viewership'] > df['total_viewership'].quantile(0.66):
            engagement = 'High'
        elif row['total_viewership'] < df['total_viewership'].quantile(0.33):
            engagement = 'Low'

        record = MatchRecord(
            date=row['date'],
            team1=row['team1'],
            team2=row['team2'],
            importance=row['importance'],
            is_weekend=row['is_weekend'],
            is_prime_time=row['is_prime_time'],
            google_trends_score=row['google_trends_score'],
            social_media_score=row['social_media_score'],
            player_popularity_score=row['player_popularity_score'],
            streaming_viewership=row['streaming_viewership'],
            tv_viewership=row['tv_viewership'],
            total_viewership=row['total_viewership'],
            engagement_label=engagement
        )
        db.add(record)

    db.commit()
    return {"message": f"Seeded {len(df)} records."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
