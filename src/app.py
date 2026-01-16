from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import joblib
from fastapi import Form



from src.loop_engine import loop_engine
from src.technique_engine import technique_engine

# Load model
model = joblib.load("experiments/baseline_v1/model.pkl")
vectorizer = joblib.load("experiments/baseline_v1/vectorizer.pkl")

LABELS = [
    "M1","M2","M3","M4","M5","M6",
    "M7","M8","M9","M10","M11","M12"
]

app = FastAPI()
templates = Jinja2Templates(directory="templates")

class TextInput(BaseModel):
    text: str

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/analyze_form", response_class=HTMLResponse)
def analyze_form(request: Request, text: str = Form(...)):

    X = vectorizer.transform([text])
    probs = model.predict_proba(X)[0]
    mech_probs = dict(zip(LABELS, probs))

    actions = loop_engine(mech_probs)
    responses = technique_engine(actions)

    result = {
        "mechanisms": mech_probs,
        "responses": responses
    }

    return templates.TemplateResponse(
        "index.html",
        {"request": request, "result": result}
    )
