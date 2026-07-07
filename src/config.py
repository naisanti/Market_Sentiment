from dotenv import load_dotenv
import os

load_dotenv()

# Archivos
INPUT_PATH = os.getenv("INPUT_PATH")
OUTPUT_DIR = os.getenv("OUTPUT_DIR")

# Interactive Brokers
TWS_HOST = os.getenv("TWS_HOST")
TWS_PORT = int(os.getenv("TWS_PORT"))
TWS_CLIENT_ID = int(os.getenv("TWS_CLIENT_ID"))

# Excel
MASTER_SHEET = "Registry"
STATUS_COL = "Status"
PENDING_VAL = "Pending"

# Crear carpeta de salida si no existe
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Horarios
HRS = {
    "PM_open":  "04:00:00",
    "PM_close": "09:29:00",
    "TH_open":  "09:30:00",
    "TH_close": "15:59:00",
    "AH_open":  "16:00:00",
    "AH_close": "20:00:00",
}
