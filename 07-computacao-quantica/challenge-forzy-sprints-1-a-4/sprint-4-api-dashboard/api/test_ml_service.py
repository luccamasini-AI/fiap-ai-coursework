from api.ml_service import predict_motor_status, AVAILABLE_MODELS

def test_predict_motor_status_normal():
    sensor_data = {
        "vibration_rms": 2.0,
        "temperature_c": 50.0
    }
    
    result = predict_motor_status(sensor_data, use_quantum=False)
    
    assert result["status"] == "Operação Normal"
    assert result["model_used"] == AVAILABLE_MODELS[1]
    assert 1.0 <= result["risk_of_failure_pct"] <= 30.0
    assert 95.0 <= result["confidence_pct"] <= 99.9

def test_predict_motor_status_anomaly():
    sensor_data = {
        "vibration_rms": 7.0,
        "temperature_c": 90.0
    }
    
    result = predict_motor_status(sensor_data, use_quantum=False)
    
    assert result["status"] == "Anomalia Detectada"
    assert 80.0 <= result["risk_of_failure_pct"] <= 99.9

def test_predict_motor_status_alert():
    sensor_data = {
        "vibration_rms": 6.0,
        "temperature_c": 81.0
    }
    
    result = predict_motor_status(sensor_data, use_quantum=False)
    
    assert result["status"] == "Alerta de Manutenção"
    assert 50.0 <= result["risk_of_failure_pct"] <= 79.9

def test_predict_motor_status_quantum_penalty():
    sensor_data = {
        "vibration_rms": 2.0,
        "temperature_c": 50.0
    }
    
    result = predict_motor_status(sensor_data, use_quantum=True)
    
    assert result["model_used"] == AVAILABLE_MODELS[0]
    # Em caso normal, confiança fica entre 95 e 99.9. Com penalidade de 0.85, 
    # deve estar entre 95*0.85 (80.75) e 99.9*0.85 (84.91)
    assert 80.0 <= result["confidence_pct"] <= 85.0
