import os
import sys
import ctypes
import platform

# ==== BLACKWELL BRIDGE v1.1 - GITHUB READY ====
# Optimización: NVIDIA RTX 5070 | CUDA 13.1 | sm_120
# Arquitectura: Playcode Independent Deployment
# ==============================================

APP_NAME = "tiktok_converter"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. DETECCIÓN DE ENTORNO (Sincronía con Playcode o Standalone)
# Si el script detecta que está en el búnker, usa el Hub. Si no, usa local.
PLAYCODE_HUB = r"F:\Playcode_Project\Global_Library_Hub"
if os.path.exists(PLAYCODE_HUB):
    HUB_PATH = PLAYCODE_HUB
else:
    # Modo independiente para despliegue en GitHub
    HUB_PATH = BASE_DIR

# 2. PROTOCOLO BRIDGE: INYECCIÓN DE DLLs (TORCH/CUDA 13.1)
# Vital para que la serie 50 reconozca las librerías en Windows
def blackwell_dll_injection():
    if platform.system() == "Windows":
        # Intentamos localizar CUDA Toolkit desde variables de entorno
        cuda_path = os.environ.get("CUDA_PATH_V13_1") or os.environ.get("CUDA_PATH")
        if cuda_path:
            bin_path = os.path.join(cuda_path, "bin")
            if os.path.exists(bin_path):
                try:
                    os.add_dll_directory(bin_path)
                    return True
                except Exception:
                    pass
    return False

# Inyección inmediata al importar el Bridge
blackwell_dll_injection()

# 3. GESTIÓN DE SALIDA Y PERSISTENCIA
# Los resultados se guardarán siempre en una carpeta 'Salida' relativa al App
OUTPUT_DIR = os.path.join(BASE_DIR, "Salida")
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

# 4. VARIABLES DE ENTORNO SOBERANAS (Utilizadas por main.py)
os.environ["BLACKWELL_APP_DIR"] = BASE_DIR
os.environ["BLACKWELL_OUTPUT"] = OUTPUT_DIR

def get_path(*args):
    """Generador de rutas dinámicas: Prohibidas las rutas absolutas manuales."""
    return os.path.join(BASE_DIR, *args)

# Mensaje de inicialización de consola industrial
print(f"==== {APP_NAME.upper()} BRIDGE ACTIVE ====")
print(f"Target: RTX 5070 | CUDA 13.1 | sm_120")
print(f"Status: Mode {'Bunker' if HUB_PATH == PLAYCODE_HUB else 'Standalone'}")
print("============================================")