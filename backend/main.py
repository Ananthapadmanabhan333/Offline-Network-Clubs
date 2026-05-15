from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict, Optional
import numpy as np
from scipy.spatial.distance import cosine
import uvicorn

app = FastAPI(title="CONCLAVE Core API", version="1.0.0")

# --- Models ---
class MemberProfile(BaseModel):
    id: str
    embedding: List[float] # 1536-dim vector
    skills: List[str]
    goals: List[str]
    rt_score: float
    communication_style: str

class SeatingRequest(BaseModel):
    members: List[MemberProfile]
    table_size: int = 6

# --- Logic: Matching Engine ---
class MatchingEngine:
    def __init__(self, weights=None):
        self.weights = weights or {"value_sim": 0.5, "skill_div": 0.2, "goal_comp": 0.3}

    def calculate_compatibility(self, m1: MemberProfile, m2: MemberProfile) -> float:
        # Value Similarity
        vec1 = np.array(m1.embedding)
        vec2 = np.array(m2.embedding)
        val_sim = 1 - cosine(vec1, vec2) if np.any(vec1) and np.any(vec2) else 0

        # Skill Diversity
        s1, s2 = set(m1.skills), set(m2.skills)
        shared = s1.intersection(s2)
        total = s1.union(s2)
        skill_div = 1 - (len(shared) / len(total)) if total else 1.0

        # Goal Complementarity
        goal_match = 0.0
        for goal in m1.goals:
            if goal in s2: goal_match += 0.5
        for goal in m2.goals:
            if goal in s1: goal_match += 0.5
        goal_comp = min(1.0, goal_match)

        return (
            self.weights["value_sim"] * val_sim +
            self.weights["skill_div"] * skill_div +
            self.weights["goal_comp"] * goal_comp
        )

# --- Endpoints ---
@app.get("/")
async def health_check():
    return {"status": "online", "system": "CONCLAVE"}

@app.post("/engine/optimize-seating")
async def optimize_seating(request: SeatingRequest):
    engine = MatchingEngine()
    remaining = list(request.members)
    tables = []

    while len(remaining) > 0:
        # Start new table
        current_table = [remaining.pop(0)]
        
        while len(current_table) < request.table_size and len(remaining) > 0:
            best_match = None
            best_score = -1.0
            
            for candidate in remaining:
                avg_score = np.mean([engine.calculate_compatibility(candidate, m) for m in current_table])
                if avg_score > best_score:
                    best_score = avg_score
                    best_match = candidate
            
            if best_match:
                current_table.append(best_match)
                remaining.remove(best_match)
        
        tables.append([m.id for m in current_table])
    
    return {"tables": tables, "count": len(tables)}

@app.post("/reputation/calculate")
async def calculate_reputation(current_score: float, streak: int, feedback: float, referrals: int, months_inactive: int):
    # Simplified version for the API
    attendance_bonus = min(2.0, streak * 0.1)
    feedback_bonus = (feedback - 3.0) * 0.5
    referral_bonus = min(3.0, referrals * 0.5)
    
    new_score = current_score + attendance_bonus + feedback_bonus + referral_bonus
    decay_factor = (0.95) ** months_inactive
    final_score = max(0.0, min(10.0, new_score * decay_factor))
    
    return {"rt_score": round(final_score, 2)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
