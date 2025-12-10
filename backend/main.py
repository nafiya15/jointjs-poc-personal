from fastapi import FastAPI, File, UploadFile, HTTPException
import uuid
from db import svg_collection

app = FastAPI()

@app.put("/api/v1/svg")
async def upload_svg(file: UploadFile = File(...)):
    # Check file exists
    if not file:
        raise HTTPException(status_code=400, detail="File is required")

    # Check SVG type
    if file.content_type != "image/svg+xml":
        raise HTTPException(status_code=400, detail="Only SVG files are allowed")

    # Read SVG as text
    svg_text = (await file.read()).decode("utf-8")

    # Create UUID
    image_id = str(uuid.uuid4())

    # Save into MongoDB
    svg_collection.insert_one({
        "uuid": image_id,
        "image": svg_text
    })

    return {"uuid": image_id}
@app.get("/")
def home():
    return {"message": "API is working"}



















