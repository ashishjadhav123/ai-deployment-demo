import os
import logging

from fastapi import FastAPI

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

APP_ENV = os.getenv("APP_ENV", "development")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

app = FastAPI(
    title="AI Engineer Deployment API",
    version=APP_VERSION
)


@app.get("/")
def home():

    logger.info("Home endpoint accessed")

    return {
        "message": "FastAPI deployed successfully",
        "environment": APP_ENV,
        "version": APP_VERSION
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.get("/predict")
def predict(amount: float):

    # Simulated AI prediction
    risk = "High" if amount > 10000 else "Low"

    logger.info("Prediction completed")

    return {
        "amount": amount,
        "risk": risk
    }