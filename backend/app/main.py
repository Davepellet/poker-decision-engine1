from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.decision import router as decision_router

app = FastAPI(title="Poker Strategy Engine")

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # fine for dev/demo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(decision_router)

@app.get("/")
def root():
    return {"status": "Poker engine running"}
