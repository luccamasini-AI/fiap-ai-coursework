from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from datetime import datetime

from api.config import settings
from api.ml_service import predict_motor_status, PredictionResult

app = FastAPI(
    title=settings.api_title,
    description=settings.api_description,
    version=settings.api_version
)

class SensorData(BaseModel):
    timestamp: float
    vibration_rms: float
    temperature_c: float
    pressure_psi: float
    harmonics_thd: float
    use_quantum: bool = Field(default=False, description="Toggle para forçar inferência no backend Quântico (Qiskit AerSimulator).")

class EnrichedSensorData(SensorData):
    human_time: str
    machine_status: str
    risk_pct: float
    confidence_pct: float
    model_used: str

class SensorHistoryRepository:
    """Repositório In-Memory encapsulado para os dados do sensor."""
    def __init__(self, max_records: int):
        self.history: List[Dict[str, Any]] = []
        self.max_records = max_records

    def add_record(self, record: dict) -> None:
        self.history.append(record)
        if len(self.history) > self.max_records:
            self.history.pop(0)
            
    def get_all(self) -> List[Dict[str, Any]]:
        return self.history
        
    def get_latest(self) -> dict | None:
        return self.history[-1] if self.history else None

# Singleton state for the PoC
_repository_instance = SensorHistoryRepository(max_records=settings.max_history_records)

def get_repository() -> SensorHistoryRepository:
    return _repository_instance

@app.post("/sensor", status_code=201)
def receive_sensor_data(data: SensorData, repo: SensorHistoryRepository = Depends(get_repository)):
    """Recebe leituras de sensores e retorna o diagnóstico (anomalia e risco de falha)."""
    try:
        payload = data.model_dump()
        use_qml = payload.pop("use_quantum", False)
        
        # Invocação do pipeline de inferência híbrida
        prediction: PredictionResult = predict_motor_status(payload, use_quantum=use_qml)
        
        enriched_data = {
            **payload,
            "human_time": datetime.fromtimestamp(payload["timestamp"]).strftime("%H:%M:%S"),
            "machine_status": prediction["status"],
            "risk_pct": prediction["risk_of_failure_pct"],
            "confidence_pct": prediction["confidence_pct"],
            "model_used": prediction["model_used"]
        }
        
        repo.add_record(enriched_data)
            
        return {
            "message": "Inferência realizada com sucesso.",
            "data": enriched_data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")

@app.get("/dashboard")
def get_dashboard_data(repo: SensorHistoryRepository = Depends(get_repository)):
    """Retorna o histórico recente para o Digital Twin."""
    history = repo.get_all()
    latest = repo.get_latest()
    
    return {
        "total_records": len(history),
        "history": history,
        "current_status": latest["machine_status"] if latest else "Desconhecido",
        "current_risk": latest["risk_pct"] if latest else 0.0,
        "current_model": latest["model_used"] if latest else "-",
        "current_confidence": latest["confidence_pct"] if latest else 0.0
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
