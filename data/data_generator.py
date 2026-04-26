import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_mock_data(n_matches=100):
    teams = ['CSK', 'MI', 'RCB', 'Kolkata Knight Riders', 'Delhi Capitals', 'Punjab Kings', 'Rajasthan Royals', 'Sunrisers Hyderabad', 'Gujarat Titans', 'Lucknow Super Giants']
    importance_levels = ['League', 'Playoffs', 'Final']

    data = []
    start_date = datetime(2024, 3, 22)

    for i in range(n_matches):
        match_date = start_date + timedelta(days=i % 60)
        team1, team2 = random.sample(teams, 2)
        importance = 'League'
        if i > 80: importance = 'Playoffs'
        if i == n_matches - 1: importance = 'Final'

        is_weekend = match_date.weekday() >= 5
        is_prime_time = random.choice([True, True, False]) # More prime time matches

        rivalry_pairs = [('CSK', 'MI'), ('RCB', 'MI'), ('CSK', 'RCB')]
        is_rivalry = (team1, team2) in rivalry_pairs or (team2, team1) in rivalry_pairs

        base_trend = random.randint(30, 70)
        if is_rivalry: base_trend += 25
        if importance == 'Playoffs': base_trend += 15
        if importance == 'Final': base_trend += 40

        google_trends_score = min(100, base_trend + random.randint(-5, 10))
        social_media_score = min(100, (google_trends_score * 0.8) + random.randint(0, 20))

        player_score = random.randint(50, 95) if is_rivalry else random.randint(30, 80)

        total_viewership = (google_trends_score * 0.5) + (social_media_score * 0.3) + (player_score * 0.2)
        total_viewership *= (1.2 if is_weekend else 1.0)
        total_viewership *= (1.3 if is_prime_time else 0.9)

        streaming_ratio = 0.6 + (random.random() * 0.15)
        streaming_viewership = total_viewership * streaming_ratio
        tv_viewership = total_viewership * (1 - streaming_ratio)

        data.append({
            'match_id': i + 1,
            'date': match_date.strftime('%Y-%m-%d'),
            'team1': team1,
            'team2': team2,
            'importance': importance,
            'is_weekend': int(is_weekend),
            'is_prime_time': int(is_prime_time),
            'google_trends_score': google_trends_score,
            'social_media_score': social_media_score,
            'player_popularity_score': player_score,
            'streaming_viewership': round(streaming_viewership, 2),
            'tv_viewership': round(tv_viewership, 2),
            'total_viewership': round(total_viewership, 2)
        })

    df = pd.DataFrame(data)
    df.to_csv('d:/Simple projects/View Analysis/data/match_data.csv', index=False)
    print(f"Generated {n_matches} matches data.")

if __name__ == "__main__":
    generate_mock_data(150)
