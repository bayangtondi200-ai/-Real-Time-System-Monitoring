import psutil
import time
import json
import logging
from colorama import Fore, init
from config import *

init(autoreset=True)

logging.basicConfig(
    filename='alerts/alerts.log',
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

def check_resources():

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    metrics = {
        "cpu": cpu,
        "ram": ram,
        "disk": disk,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    with open("dashboard/metrics.json", "w") as file:
        json.dump(metrics, file, indent=4)

    if cpu > CPU_THRESHOLD:
        alert = f"ALERTE CPU : {cpu}%"
        print(Fore.RED + alert)
        logging.warning(alert)

    if ram > RAM_THRESHOLD:
        alert = f"ALERTE RAM : {ram}%"
        print(Fore.YELLOW + alert)
        logging.warning(alert)

    if disk > DISK_THRESHOLD:
        alert = f"ALERTE DISQUE : {disk}%"
        print(Fore.MAGENTA + alert)
        logging.warning(alert)

    print(
        Fore.GREEN +
        f"CPU={cpu}% | RAM={ram}% | DISK={disk}%"
    )

if __name__ == "__main__":

    print("[+] Surveillance système démarrée")

    while True:
        check_resources()
        time.sleep(5)
