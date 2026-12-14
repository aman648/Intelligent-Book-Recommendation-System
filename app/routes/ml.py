from flask import Blueprint, current_app
from pathlib import Path
import json
from app.ml.train import train_and_save
from app.utils.responses import success, failure
bp=Blueprint("ml",__name__)

@bp.post("/train")
def train():
    try: result=train_and_save(current_app.config["ARTIFACT_DIR"],current_app.config["REPORT_DIR"])
    except Exception:
        current_app.logger.exception("Model training failed")
        return failure("Model training failed; inspect server logs",500,"training_error")
    return success(result,"Models trained and saved")

@bp.get("/status")
def status():
    p=Path(current_app.config["ARTIFACT_DIR"])
    return success({"content_model_exists":(p/"content_recommender.joblib").exists(),"collaborative_model_exists":(p/"collaborative_recommender.joblib").exists()})

@bp.get("/metrics")
def metrics():
    p=Path(current_app.config["REPORT_DIR"])/"evaluation_report.json"
    if not p.exists(): return failure("No evaluation report. Train models first.",404,"report_not_found")
    return success(json.loads(p.read_text()))
