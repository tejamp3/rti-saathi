from fastapi import FastAPI
from pydantic import BaseModel
from app.rti_agent import draft_rti, explain_rti_response

app = FastAPI(
    title="RTI Saathi API",
    description="AI-powered RTI assistant for Indian citizens",
    version="1.0.0"
)

class RTIRequest(BaseModel):
    problem: str
    state: str

class ExplainRequest(BaseModel):
    rti_response: str

@app.get("/")
def root():
    return {"message": "RTI Saathi API is running!"}

@app.post("/draft-rti")
def draft_rti_endpoint(request: RTIRequest):
    result = draft_rti(
        user_problem=request.problem,
        state=request.state
    )
    return {"rti_draft": result}

@app.post("/explain-response")
def explain_response_endpoint(request: ExplainRequest):
    result = explain_rti_response(request.rti_response)
    return {"explanation": result}