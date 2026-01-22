from fastapi import FastAPI
import os
import logging

# Basic logging (production-friendly)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

app = FastAPI(
    title="Production CI/CD Demo Service",
    version=os.getenv("APP_VERSION", "1.0.0")
)

@app.get("/health")
def health():
    logging.info("Health check called")
    return {"status": "ok"}

@app.get("/version")
def version():
    logging.info("Version endpoint called")
    return {
        "version": app.version,
        "environment": os.getenv("ENV", "local")
    }
