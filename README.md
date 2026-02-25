# 🔍 Offline OCR App

> **Secure, local image-to-text extraction — no internet required, no data leaves your machine.**

A full-stack offline OCR (Optical Character Recognition) application that extracts text from images entirely on your local device. Built with a **FastAPI** backend powered by **Tesseract OCR** and a clean **HTML/CSS/JavaScript** frontend.

---

## ✨ Features

- 📷 **Image Upload** — Upload images via click or drag & drop
- 🔡 **Text Extraction** — Accurate OCR powered by Tesseract
- 📋 **Confidence Scores & Bounding Boxes** — Detailed word-level extraction data
- 🕘 **History Tracking** — View previously processed images and their extracted text
- 💾 **Persistent Storage** — Results saved locally as JSON files
- 🔒 **100% Offline** — All processing happens on your machine; nothing is sent to the cloud
- 📱 **Responsive UI** — Clean and responsive two-column layout

---

## 🗂️ Project Structure

```
offline_ocr_app/
├── backend/
│   ├── main.py           # FastAPI server — upload, history endpoints
│   ├── ocr_engine.py     # Tesseract OCR wrapper using pytesseract + Pillow
│   └── requirements.txt  # Python dependencies
├── frontend/
│   └── index.html        # Single-page frontend (HTML/CSS/JS)
├── output/
│   ├── data.json         # Full history of all OCR extractions
│   └── results.json      # Latest extraction result
└── README.md
```

---

## 🛠️ Tech Stack

| Layer    | Technology                        |
|----------|-----------------------------------|
| Backend  | Python, FastAPI, Uvicorn          |
| OCR      | Tesseract OCR, pytesseract, Pillow |
| Frontend | HTML5, CSS3, Vanilla JavaScript   |
| Storage  | Local JSON files                  |

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+**
- **Tesseract OCR** installed on your system

#### Install Tesseract

**macOS (Homebrew):**
```bash
brew install tesseract
```

**Ubuntu / Debian:**
```bash
sudo apt-get install tesseract-ocr
```

**Windows:**
Download and install from the [official Tesseract GitHub releases](https://github.com/tesseract-ocr/tesseract/releases).

---

### Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/TarunPh25/offline_ocr_app.git
   cd offline_ocr_app
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate        # macOS / Linux
   venv\Scripts\activate           # Windows
   ```

3. **Install Python dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

---

### Running the App

Start the FastAPI backend server from inside the `backend/` directory:

```bash
cd backend
uvicorn main:app --reload
```

Then open your browser and navigate to:

```
http://localhost:8000
```

The frontend is served directly by FastAPI — no separate frontend server is needed!

---

## 📡 API Endpoints

| Method | Endpoint   | Description                              |
|--------|------------|------------------------------------------|
| `POST` | `/upload`  | Upload an image and extract text via OCR |
| `GET`  | `/history` | Retrieve the list of all past extractions |
| `GET`  | `/`        | Serve the frontend HTML page             |

### Example Response — `/upload`

```json
{
  "id": "a1b2c3d4-...",
  "filename": "document.png",
  "local_path": "uploads/a1b2c3d4-....png",
  "extracted_text": "Hello World This is OCR",
  "details": [
    {
      "text": "Hello",
      "confidence": 0.98,
      "bbox": [[10, 20], [80, 20], [80, 45], [10, 45]]
    }
  ]
}
```

---

## 🖼️ How It Works

1. User uploads an image through the drag-and-drop UI.
2. The image is sent via `POST /upload` to the FastAPI backend.
3. The backend saves the image locally and runs it through **Tesseract OCR** using `pytesseract`.
4. Extracted text along with word-level confidence scores and bounding boxes are returned as JSON.
5. The result is displayed in the frontend and saved to `output/data.json` for history tracking.

---

## 📦 Dependencies

### Backend (`backend/requirements.txt`)

```
fastapi
uvicorn
python-multipart
pytesseract
pillow
```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!  
Feel free to open an [issue](https://github.com/TarunPh25/offline_ocr_app/issues) or submit a pull request.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Tarun Phogat**  
GitHub: [@TarunPh25](https://github.com/TarunPh25)
