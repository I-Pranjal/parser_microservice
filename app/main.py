# app/main.py
from fastapi import FastAPI, File, UploadFile, HTTPException
from app.utils.parser import extract_text
from app.utils.chunker import chunk_text

app = FastAPI()

@app.post("/parse")
async def parse_file(file: UploadFile = File(...), chunk_size: int = 400):
    try:
        contents = await file.read()
        text = extract_text(file.filename, contents)
        chunks = chunk_text(text, chunk_size)
        return {"chunks": chunks}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
