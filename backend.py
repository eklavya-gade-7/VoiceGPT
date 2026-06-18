import os
import shutil
import tempfile

from fastapi import FastAPI, File, UploadFile

from transcribe import process_audio

app = FastAPI()


@app.post("/ask")
def ask(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name
    try:
        question, answer = process_audio(tmp_path)
    finally:
        os.remove(tmp_path)
    return {"question": question, "answer": answer}
