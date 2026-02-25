from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import shutil
import uuid
import json
import os
from typing import List
from ocr_engine import extract_text

app = FastAPI(title="Offline OCR Service")

# Setup Data Directories
# We use ../output to save to the project root output directory, matching user expectations
os.makedirs("uploads", exist_ok=True)
OUTPUT_DIR = "../output"
os.makedirs(OUTPUT_DIR, exist_ok=True)
DATA_FILE = os.path.join(OUTPUT_DIR, "data.json")
RESULTS_FILE = os.path.join(OUTPUT_DIR, "results.json")

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    try:
        file_id = str(uuid.uuid4())
        file_extension = file.filename.split(".")[-1]
        file_name = f"{file_id}.{file_extension}"
        image_path = os.path.join("uploads", file_name)

        with open(image_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Run OCR
        extracted_data = extract_text(image_path)
        
        # Construct Record
        record = {
            "id": file_id,
            "filename": file.filename,
            "local_path": image_path,
            "extracted_text": " ".join([item['text'] for item in extracted_data]),
            "details": extracted_data
        }

        # Save to History
        history = load_data()
        history.insert(0, record) # Prepend
        save_data(history)

        # Also save latest result to results.json (for user convenience/legacy support)
        with open(RESULTS_FILE, "w") as f:
            json.dump(record, f, indent=4)

        return JSONResponse(status_code=200, content=record)

    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
async def get_history():
    return load_data()

# Serve Frontend (Must be last)
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Mount the frontend directory
app.mount("/static", StaticFiles(directory="../frontend"), name="static")

@app.get("/")
async def read_index():
    return FileResponse("../frontend/index.html")
