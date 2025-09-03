import requests
import time
import platform
from dotenv import load_dotenv
import os

load_dotenv()  # carrega variáveis do .env

URL = os.getenv("TICKET_API_URL")


def send_alert():
    sistema = platform.system()

    if sistema == "Windows":
        import winsound
        for _ in range(5):  # toca 5 vezes
            winsound.Beep(1000, 500)  # frequência (Hz), duração (ms)
            time.sleep(0.2)
    else:
        for _ in range(5):
            print('✅✅✅✅✅')  
            time.sleep(0.5)

def check_tickets():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        data = response.json()

        # acessa os setores corretamente
        setores = data.get("detail", {}).get("responseData", [])
        

  
        for sector in setores:
            name = sector.get("name")
            status = sector.get("status")
            
            
            if name == "SANTA CRUZ - 2º Anel Noroeste - Portões A e B"  and status == "available":
                print(f"🚨 INGRESSO DISPONÍVEL: {status}")
                send_alert()
                
        print("Nenhum ingresso disponível ainda.")
    except Exception as e:
        print("Erro na requisição:", e)
    return False

if __name__ == "__main__":
    while True:
        print("Checando ingressos...")
        available = check_tickets()
        if available:
            # break  
            pass
        time.sleep(60)  # espera 5 minutos
