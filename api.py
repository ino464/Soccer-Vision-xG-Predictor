from fastapi import FastAPI
from pydantic import BaseModel, Field

from predict_shot import predict_xg

app = FastAPI(title="Soccer xG Predictor")


class Shot(BaseModel):
    x: float = Field(ge=0, le=120)
    y: float = Field(ge=0, le=80)
    header: bool = False
    blockers: int = Field(default=0, ge=0, le=10)
    keeper: bool = True


@app.get("/")
def home():
    return {"message": "xG API is running"}


@app.post("/predict")
def predict(shot: Shot):
    xg = predict_xg(shot.x, shot.y, int(shot.header), shot.blockers, int(shot.keeper))
    return {"xg": round(float(xg), 3)}