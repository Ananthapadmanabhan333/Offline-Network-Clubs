import numpy as np
from typing import List, Dict, Any
from dataclasses import dataclass
from scipy.spatial.distance import cosine

@dataclass
class Member:
    id: str
    embedding: np.ndarray  # 1536-dim vector representing values/interests
    skills: List[str]
    goals: List[str]
    rt_score: float
    communication_style: str

class ConclaveMatchingEngine:
    """
    World-class matching engine for high-trust offline networking.
    Optimizes for: 
    1. Value Alignment (High Cosine Similarity)
    2. Cognitive Diversity (Skill Variance)
    3. Goal Complementarity (Giver/Seeker Match)
    """

    def __init__(self, weights: Dict[str, float] = None):
        self.weights = weights or {
            "value_sim": 0.5,
            "skill_div": 0.2,
            "goal_comp": 0.3
        }

    def calculate_compatibility(self, member_a: Member, member_b: Member) -> float:
        # 1. Value Similarity (Cosine Similarity of Embeddings)
        # We want high similarity for core values to ensure rapport.
        val_sim = 1 - cosine(member_a.embedding, member_b.embedding)

        # 2. Skill Diversity
        # We want *low* overlap in skills to maximize learning/collision.
        shared_skills = set(member_a.skills).intersection(set(member_b.skills))
        all_skills = set(member_a.skills).union(set(member_b.skills))
        skill_div = 1 - (len(shared_skills) / len(all_skills)) if all_skills else 0

        # 3. Goal Complementarity
        # Heuristic: Check if member A's goals can be helped by member B's skills and vice versa.
        # This is simplified for the demo.
        goal_match = 0.0
        for goal in member_a.goals:
            if goal in member_b.skills:
                goal_match += 0.5
        for goal in member_b.goals:
            if goal in member_a.skills:
                goal_match += 0.5
        
        goal_comp = min(1.0, goal_match)

        # Weighted Score
        score = (
            self.weights["value_sim"] * val_sim +
            self.weights["skill_div"] * skill_div +
            self.weights["goal_comp"] * goal_comp
        )

        return score

    def optimize_seating(self, members: List[Member], table_size: int = 6) -> List[List[Member]]:
        """
        Partition a list of members into highly optimized tables.
        Uses a greedy optimization approach for the MVP.
        """
        remaining_members = list(members)
        tables = []

        while len(remaining_members) >= table_size:
            # Start with a random member or the one with the highest RT score
            current_table = [remaining_members.pop(0)]
            
            while len(current_table) < table_size:
                best_match = None
                best_score = -1.0
                
                for candidate in remaining_members:
                    # Score against the average of the current table
                    avg_score = np.mean([
                        self.calculate_compatibility(candidate, m) 
                        for m in current_table
                    ])
                    
                    if avg_score > best_score:
                        best_score = avg_score
                        best_match = candidate
                
                if best_match:
                    current_table.append(best_match)
                    remaining_members.remove(best_match)
            
            tables.append(current_table)
        
        # Add remaining members to the last table if any
        if remaining_members:
            if tables:
                tables[-1].extend(remaining_members)
            else:
                tables.append(remaining_members)
                
        return tables

# Example Usage
if __name__ == "__main__":
    # Mock data generation
    def mock_embedding(): return np.random.rand(1536)
    
    members = [
        Member(
            id=f"M{i}", 
            embedding=mock_embedding(), 
            skills=["AI", "Scaling", "Sales"] if i % 2 == 0 else ["BioTech", "Philosophy", "Design"],
            goals=["Finding Co-founder", "Learning BioTech"] if i % 2 == 0 else ["Investment", "Social Ethics"],
            rt_score=4.5,
            communication_style="Direct"
        ) for i in range(20)
    ]

    engine = ConclaveMatchingEngine()
    seating_plan = engine.optimize_seating(members, table_size=5)

    for i, table in enumerate(seating_plan):
        print(f"Table {i+1}: {[m.id for m in table]}")
