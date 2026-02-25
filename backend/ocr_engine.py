import pytesseract
from PIL import Image
import sys

# Initialize Tesseract
print("Initializing Real OCR Engine (Tesseract)...")
# Tesseract is an external binary, pytesseract is the wrapper.
print("OCR Engine (Tesseract) Ready.")

def extract_text(image_path):
    """
    Extracts actual text from an image file using Tesseract.
    """
    try:
        print(f"Processing image with Tesseract: {image_path}")
        
        # Open image with Pillow
        img = Image.open(image_path)
        
        # Extract text (simple string output)
        text_raw = pytesseract.image_to_string(img)
        
        # Get detailed data for bounding boxes (optional, but good for structure)
        # For simplicity in this 'results' format, we'll just split lines 
        # because pytesseract.image_to_data is more complex to parse into the 
        # exact format we used before without more processing.
        
        # Let's try to match the previous structure: list of {text, confidence, bbox}
        # We will use image_to_data to get this info.
        data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
        
        output = []
        n_boxes = len(data['text'])
        for i in range(n_boxes):
            if int(data['conf'][i]) > 0: # Filter out low confidence/empty
                text = data['text'][i].strip()
                if not text: continue
                
                (x, y, w, h) = (data['left'][i], data['top'][i], data['width'][i], data['height'][i])
                output.append({
                    "text": text,
                    "confidence": float(data['conf'][i]) / 100.0,
                    # Format bbox as 4 points [[x,y], [x+w, y], [x+w, y+h], [x, y+h]]
                    "bbox": [
                        [x, y],
                        [x + w, y],
                        [x + w, y + h],
                        [x, y + h]
                    ]
                })

        # Fallback if structured data fails or is empty but raw text exists
        if not output and text_raw.strip():
             return [{"text": line, "confidence": 1.0, "bbox": []} for line in text_raw.split('\n') if line.strip()]

        return output
    except Exception as e:
        print(f"Error extracting text: {e}")
        import traceback
        traceback.print_exc()
        return []
