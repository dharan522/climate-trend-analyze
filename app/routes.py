from flask import Blueprint, render_template
import pandas as pd
from app.utils import preprocess, detect_anomalies

main = Blueprint('main', __name__)

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/dashboard")
def dashboard():
    df = pd.read_csv("data/climate_data.csv")
    df = preprocess(df)
    df = detect_anomalies(df)

    return render_template(
        "dashboard.html",
        dates=df['date'].astype(str).tolist(),
        temp=df['temperature'].tolist(),
        rainfall=df['rainfall'].tolist(),
        humidity=df['humidity'].tolist(),
        anomalies=df['anomaly'].tolist()
    )