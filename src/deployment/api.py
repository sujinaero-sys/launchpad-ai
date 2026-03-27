from fastapi import FastAPI
from src.models.predict import predict

app = FastAPI()

@app.get("/")
def home():
    return {"status":"running"}

@app.post("/predict")
def p(d:dict):
    r = predict([
        d["temperature"],
        d["pressure"],
        d["vibration"],
        d["flow_rate"]
    ])
    return {"failure":r}
