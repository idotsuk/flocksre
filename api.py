from typing import List

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field

from triage import TriageReport, triage

load_dotenv()


class Signal(BaseModel):
    source: str = Field(min_length=1)
    message: str = Field(min_length=1)


class TriageRequest(BaseModel):
    order_id: str = Field(min_length=1)
    city: str = Field(min_length=1)
    signals: List[Signal] = Field(min_length=1)


app = FastAPI()


@app.post("/triage")
def post_triage(req: TriageRequest) -> TriageReport:
    return triage(req.model_dump())
