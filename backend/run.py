import os
import sys

backend_dir = os.path.dirname(os.path.abspath(__file__))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from growthx_app.main import app
import uvicorn

if __name__ == "__main__":
    print("[GrowthX] Starting Agentic Commerce Server on http://127.0.0.1:8000 ...")
    uvicorn.run(app, host="127.0.0.1", port=8000)
