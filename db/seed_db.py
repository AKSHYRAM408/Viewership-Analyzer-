import pandas as pd
import os
import sys
from sqlalchemy.orm import Session

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.database import SessionLocal, MatchRecord, init_db

def seed():
    init_db()
    db = SessionLocal()

    csv_path = 'd:/Simple projects/View Analysis/data/match_data.csv'
    if not os.path.exists(csv_path):
        print("CSV file not found.")
        return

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
    print(f"Seeded {len(df)} records into the database.")
    db.close()

if __name__ == "__main__":
    seed()
