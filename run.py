import subprocess
import sys

print("Starting FastAPI...")
subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.main:app", "--reload"])

print("Starting Streamlit...")
subprocess.Popen([sys.executable, "-m", "streamlit", "run", "frontend/app.py"])

input("Press ENTER to stop...\n")