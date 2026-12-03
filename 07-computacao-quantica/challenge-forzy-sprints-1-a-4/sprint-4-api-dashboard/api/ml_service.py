import random
from typing import TypedDict

AVAILABLE_MODELS = ["QSVC (Quantum)", "Random Forest (Classical)"]

class PredictionResult(TypedDict):
    status: str
    risk_of_failure_pct: float
    confidence_pct: float
    model_used: str

# Thresholds (Evitando magic numbers)
VIBRATION_ANOMALY_THRESHOLD = 6.5
TEMPERATURE_ANOMALY_THRESHOLD = 85.0

VIBRATION_ALERT_THRESHOLD = 5.8
TEMPERATURE_ALERT_THRESHOLD = 80.0

def _simulate_inference(vibration: float, temperature: float) -> tuple[str, float, float]:
    """Extrai a lógica de mock baseado em regras para facilitar testes e manutenibilidade."""
    if vibration > VIBRATION_ANOMALY_THRESHOLD or temperature > TEMPERATURE_ANOMALY_THRESHOLD:
        status = "Anomalia Detectada"
        risk = round(random.uniform(80.0, 99.9), 2)
        confidence = round(random.uniform(90.0, 99.9), 2)
        return status, risk, confidence
        
    if vibration > VIBRATION_ALERT_THRESHOLD or temperature > TEMPERATURE_ALERT_THRESHOLD:
        status = "Alerta de Manutenção"
        risk = round(random.uniform(50.0, 79.9), 2)
        confidence = round(random.uniform(85.0, 95.0), 2)
        return status, risk, confidence
        
    status = "Operação Normal"
    risk = round(random.uniform(1.0, 30.0), 2)
    confidence = round(random.uniform(95.0, 99.9), 2)
    return status, risk, confidence

def predict_motor_status(sensor_data: dict, use_quantum: bool = False) -> PredictionResult:
    """
    Serviço de Inferência Híbrida (Mock PoC).
    Carrega os modelos validados da Sprint 1/2 e executa a inferência.
    Permite alternar entre execução clássica e quântica.
    """
    vibration = sensor_data.get("vibration_rms", 0.0)
    temperature = sensor_data.get("temperature_c", 0.0)

    model_used = AVAILABLE_MODELS[0] if use_quantum else AVAILABLE_MODELS[1]
    
    status, risk, confidence = _simulate_inference(vibration, temperature)
        
    # Na era NISQ, simuladores quânticos tendem a ter menor confiança devido ao ruído (Penalização de 15%)
    if use_quantum:
        confidence = round(confidence * 0.85, 2)

    return {
        "status": status,
        "risk_of_failure_pct": risk,
        "confidence_pct": confidence,
        "model_used": model_used
    }
