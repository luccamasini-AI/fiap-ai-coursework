import time
import random
import requests
import logging
import os
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type

logging.basicConfig(level=logging.INFO, format='%(asctime)s - [IoT Sensor] - %(message)s')

API_URL = os.getenv("API_URL", "http://localhost:8000/sensor")
INTERVAL_SECONDS = int(os.getenv("INTERVAL_SECONDS", "2"))

def generate_sensor_data() -> dict:
    """Gera dados simulados e decide aleatoriamente qual backend de ML invocar."""
    return {
        "timestamp": time.time(),
        "vibration_rms": round(random.gauss(5.0, 0.5), 2),
        "temperature_c": round(random.gauss(75.0, 2.0), 1),
        "pressure_psi": round(random.gauss(30.0, 1.0), 1),
        "harmonics_thd": round(random.gauss(2.0, 0.2), 2),
        "use_quantum": random.choice([True, False])  # Alterna entre QML e Clássico
    }

@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(requests.exceptions.RequestException),
    before_sleep=lambda retry_state: logging.warning(f"Falha de conexão. Retentando em {retry_state.next_action.sleep}s...")
)
def send_data_to_api(payload: dict) -> None:
    """Envia os dados para a API com política de repetição (Exponential Backoff)."""
    response = requests.post(API_URL, json=payload, timeout=5)
    response.raise_for_status()
    logging.info(f"Dados enviados com sucesso. Status: {response.status_code}")

def run_simulation() -> None:
    logging.info(f"Iniciando simulador IoT apontando para {API_URL}...")
    time.sleep(3) 

    while True:
        try:
            sensor_data = generate_sensor_data()
            send_data_to_api(sensor_data)
        except requests.exceptions.RequestException as e:
            logging.error(f"Falha definitiva ao enviar dados após múltiplas tentativas: {e}")
        except KeyboardInterrupt:
            logging.info("Interrompido pelo usuário.")
            break
        except Exception as e:
            logging.error(f"Erro inesperado no sensor IoT: {e}")
            
        time.sleep(INTERVAL_SECONDS)

if __name__ == "__main__":
    run_simulation()
