from fastapi import FastAPI
from pydantic import BaseModel
from deep_translator import GoogleTranslator
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TranslateRequest(BaseModel):
    text: str

@app.get("/")
def home():
    return {"status": "Translation API running 🚀"}

@app.post("/arb")
def translate_to_arabic(data: TranslateRequest):
    try:
        translated = GoogleTranslator(
            source="auto",
            target="ar"
        ).translate(data.text)

        return {
            "original_text": data.text,
            "translated_text": translated
        }

    except Exception as e:
        return {"error": str(e)}
