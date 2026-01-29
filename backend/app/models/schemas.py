from pydantic import BaseModel
from typing import List, Optional

class DecisionRequest(BaseModel):
    position: str
    stack_bb: int
    ante: int
    hand: List[str]
    board: Optional[List[str]] = []

class DecisionResponse(BaseModel):
    action: str
    size: float
    confidence: float
    explanation: str
