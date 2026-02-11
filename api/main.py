from fastapi import FastAPI, UploadFile
from ocr.ocr_reader import extract_text_from_pdf
from ner.ner_model import extract_entities, validate_entities

app = FastAPI()
@app.get("/")
def home():
    return {"Welcome to the Contract Analysis API  Use /extract endpoint to upload a PDF."}
@app.post("/extract")
async def extract_entities_api(file: UploadFile):
    try:
        pdf_path = "uploaded.pdf"

        # Save uploaded file
        with open(pdf_path, "wb") as f:
            f.write(await file.read())

        # OCR
        text = extract_text_from_pdf(pdf_path)
        print("OCR TEXT:", text[:200])

        # NER
        raw_entities = extract_entities(text)
        clean_entities = validate_entities(raw_entities)

        return {"entities": clean_entities}

    except Exception as e:
        print("ERROR:", str(e))
        return {"error": str(e)}
