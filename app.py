import time
import logging
from fastapi import FastAPI
from pydantic import BaseModel

# 1. SETUP ADVANCED PRODUCTION MONITORING LOGS
logging.basicConfig(
    filename="ai_monitoring.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

app = FastAPI(title="Enterprise Monitored ML Endpoint")

# Monitor metrics kept in memory
METRICS = {
    "total_predictions_processed": 0,
    "total_processing_time_seconds": 0.0,
    "system_status": "HEALTHY"
}

class LoanApplication(BaseModel):
    user_id: int
    credit_score: int
    income_usd: float

@app.get("/")
def home():
    logging.info("System Healthcheck Endpoint triggered.")
    return {"status": "online", "monitoring": "active"}

# 2. THE MONITORED PREDICTION ENDPOINT
@app.post("/predict")
def predict_loan_approval(application: LoanApplication):
    start_time = time.time() # Start clocking the performance speed
    
    # Simulate an AI ML model classification boundary rule
    if application.credit_score >= 650 and application.income_usd >= 30000:
        decision = "APPROVED"
        confidence = 0.94
    else:
        decision = "REJECTED"
        confidence = 0.88

    # Calculate exact execution duration latency
    execution_time = time.time() - start_time
    
    # Update our system's live monitoring metrics
    METRICS["total_predictions_processed"] += 1
    METRICS["total_processing_time_seconds"] += execution_time

    # Write a detailed tracking log entry for security and analytics
    logging.info(
        f"PREDICTION LOG | User: {application.user_id} | "
        f"Score: {application.credit_score} | Income: ${application.income_usd} | "
        f"Decision: {decision} | Confidence: {confidence} | "
        f"Latency: {execution_time:.6f}s"
    )

    return {
        "user_id": application.user_id,
        "loan_decision": decision,
        "confidence_score": confidence
    }

# 3. THE LIVE HEALTH & PERFORMANCE METRICS DASHBOARD ENDPOINT
@app.get("/metrics")
def get_system_metrics():
    # Calculate average request latency speed
    total = METRICS["total_predictions_processed"]
    avg_latency = (METRICS["total_processing_time_seconds"] / total) if total > 0 else 0.0
    
    logging.info("Executive Metrics Dashboard requested.")
    
    return {
        "system_telemetry_status": METRICS["system_status"],
        "total_api_requests_received": total,
        "average_model_latency_seconds": f"{avg_latency:.6f}",
        "log_file_location": "ai_monitoring.log"
    }
