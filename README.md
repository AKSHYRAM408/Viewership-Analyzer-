# Sports Viewership Intelligence System 🏏📈

A full-stack AI-driven platform designed to predict and analyze cricket match viewership trends, specifically comparing streaming versus traditional TV engagement.

## 🚀 Overview

This system leverages machine learning to process proxy signals (Google Trends, Social Media sentiment, etc.) and match metadata to provide actionable analytics for broadcasters and sports media stakeholders.

## ✨ Features

- **Predictive Analytics**: AI models (Random Forest) that estimate viewership reach in millions.
- **Sentiment & Engagement Analysis**: Categorizes matches into High, Medium, or Low engagement based on social signals.
- **Unified Dashboard**: Clean, light-themed interface built with Chart.js for real-time visualization.
- **FastAPI Backend**: High-performance REST API handling model inference and data management.

## 🛠 Tech Stack

- **Backend**: Python, FastAPI, SQLAlchemy, SQLite
- **AI/ML**: Scikit-learn (Random Forest), Pandas, NumPy
- **Frontend**: Vanilla JavaScript, Chart.js, HTML5, CSS3
- **Dev Tools**: Uvicorn, Pickle

## 📋 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/AKSHYRAM408/Viewership-Analyzer-.git
   cd Viewership-Analyzer-
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Models & Data**:
   ```bash
   python run_setup.py
   python db/seed_db.py
   ```

## 🏃 Running the Application

1. **Start the Backend**:
   ```bash
   python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
   ```

2. **Access the Dashboard**:
   Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

3. **API Documentation**:
   Visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the interactive Swagger UI.

---
Built by [AKSHYRAM408](https://github.com/AKSHYRAM408)
