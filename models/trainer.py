import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import mean_absolute_error, accuracy_score
from sklearn.preprocessing import LabelEncoder
import os

class ViewershipModel:
    def __init__(self):
        self.regressor = RandomForestRegressor(n_estimators=100, random_state=42)
        self.classifier = RandomForestClassifier(n_estimators=100, random_state=42)
        self.le_teams = LabelEncoder()
        self.le_importance = LabelEncoder()

    def prepare_features(self, df):

        X = df[['is_weekend', 'is_prime_time', 'google_trends_score', 'social_media_score', 'player_popularity_score']].copy()

        importance_map = {'League': 0, 'Playoffs': 1, 'Final': 2}
        X['importance_score'] = df['importance'].map(importance_map)

        return X

    def train(self, csv_path):
        df = pd.read_csv(csv_path)

        df['engagement_label'] = pd.qcut(df['total_viewership'], 3, labels=['Low', 'Medium', 'High'])

        X = self.prepare_features(df)
        y_reg = df['total_viewership']
        y_clf = df['engagement_label']

        X_train, X_test, y_train, y_test = train_test_split(X, y_reg, test_size=0.2, random_state=42)
        self.regressor.fit(X_train, y_train)
        reg_mae = mean_absolute_error(y_test, self.regressor.predict(X_test))

        X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X, y_clf, test_size=0.2, random_state=42)
        self.classifier.fit(X_train_c, y_train_c)
        clf_acc = accuracy_score(y_test_c, self.classifier.predict(X_test_c))

        print(f"Regression MAE: {reg_mae:.2f}")
        print(f"Classification Accuracy: {clf_acc:.2f}")

        os.makedirs('d:/Simple projects/View Analysis/models/saved', exist_ok=True)
        with open('d:/Simple projects/View Analysis/models/saved/viewership_regressor.pkl', 'wb') as f:
            pickle.dump(self.regressor, f)
        with open('d:/Simple projects/View Analysis/models/saved/engagement_classifier.pkl', 'wb') as f:
            pickle.dump(self.classifier, f)

    def predict(self, features_dict):

        importance_map = {'League': 0, 'Playoffs': 1, 'Final': 2}

        X = pd.DataFrame([{
            'is_weekend': features_dict['is_weekend'],
            'is_prime_time': features_dict['is_prime_time'],
            'google_trends_score': features_dict['google_trends_score'],
            'social_media_score': features_dict['social_media_score'],
            'player_popularity_score': features_dict['player_popularity_score'],
            'importance_score': importance_map.get(features_dict['importance'], 0)
        }])

        viewership = self.regressor.predict(X)[0]
        engagement = self.classifier.predict(X)[0]

        return viewership, engagement

if __name__ == "__main__":
    trainer = ViewershipModel()
    trainer.train('d:/Simple projects/View Analysis/data/match_data.csv')
