# main.py

import os
import uvicorn

if __name__ == "__main__":
    uvicorn.run("app_db:app", host="0.0.0.0", port=8001, reload=True)
    # uvicorn.run("app_local:app", host="0.0.0.0", port=8001, reload=True)
