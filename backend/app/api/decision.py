from fastapi import APIRouter
from app.models.schemas import DecisionRequest, DecisionResponse
from app.engine.preflop import decide_preflop

router = APIRouter(prefix="/decision", tags=["Decision"])

@router.post("/", response_model=DecisionResponse)
def get_decision(request: DecisionRequest):
    action = decide_preflop(request.position, request.hand)

    explanation_map = {
        "raise": "This hand performs strongly from this position in standard opening ranges.",
        "call": "This hand has playable value but benefits from pot control.",
        "fold": "This hand underperforms from this position in baseline ranges."
    }

    return DecisionResponse(
        action=action,
        size=0.66 if action == "raise" else 0.0,
        confidence=0.75 if action == "raise" else 0.55,
        explanation=explanation_map[action]
    )
