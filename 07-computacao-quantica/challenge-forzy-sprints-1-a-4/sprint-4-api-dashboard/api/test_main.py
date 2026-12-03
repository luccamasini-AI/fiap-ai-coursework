import pytest
from fastapi.testclient import TestClient
from api.main import app, get_repository, SensorHistoryRepository

client = TestClient(app)

@pytest.fixture
def clean_repo():
    """Garante que cada teste rode com um repositório vazio."""
    repo = SensorHistoryRepository(max_records=10)
    app.dependency_overrides[get_repository] = lambda: repo
    yield repo
    app.dependency_overrides.clear()

def test_post_sensor_valid(clean_repo):
    payload = {
        "timestamp": 1692800000.0,
        "vibration_rms": 5.2,
        "temperature_c": 75.0,
        "pressure_psi": 30.0,
        "harmonics_thd": 2.1,
        "use_quantum": False
    }
    
    response = client.post("/sensor", json=payload)
    
    assert response.status_code == 201
    data = response.json()["data"]
    assert "machine_status" in data
    assert data["vibration_rms"] == 5.2
    assert len(clean_repo.get_all()) == 1

def test_post_sensor_invalid():
    payload = {
        "timestamp": "texto_invalido", # Erro de tipo
        "vibration_rms": 5.2
    }
    
    response = client.post("/sensor", json=payload)
    
    assert response.status_code == 422 # Unprocessable Entity

def test_get_dashboard(clean_repo):
    # Insere 2 registros
    client.post("/sensor", json={
        "timestamp": 1.0, "vibration_rms": 1.0, "temperature_c": 1.0,
        "pressure_psi": 1.0, "harmonics_thd": 1.0, "use_quantum": False
    })
    client.post("/sensor", json={
        "timestamp": 2.0, "vibration_rms": 2.0, "temperature_c": 2.0,
        "pressure_psi": 2.0, "harmonics_thd": 2.0, "use_quantum": True
    })
    
    response = client.get("/dashboard")
    assert response.status_code == 200
    
    data = response.json()
    assert data["total_records"] == 2
    assert len(data["history"]) == 2
    assert "QSVC" in data["current_model"] # O último registro usou quantum
