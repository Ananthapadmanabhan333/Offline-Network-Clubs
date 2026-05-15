import time
from typing import Dict, Optional

class ConclaveReputationSystem:
    """
    Manages the 'RT-Score' (Reputation & Trust Score).
    Uses a time-decay model and multi-signal aggregation.
    """

    def __init__(self):
        self.BASE_SCORE = 1.0
        self.MAX_SCORE = 10.0
        self.DECAY_RATE = 0.05  # Points lost per month of inactivity
        self.REFERRAL_WEIGHT = 0.5
        self.ATTENDANCE_WEIGHT = 0.3
        self.FEEDBACK_WEIGHT = 0.2

    def calculate_new_score(self, 
                            current_score: float, 
                            attendance_streak: int, 
                            avg_feedback: float, 
                            referral_count: int,
                            months_inactive: int) -> float:
        """
        RT_Score = (Base + Signal_Sum) * Decay
        """
        # 1. Signal Bonuses
        attendance_bonus = min(2.0, attendance_streak * 0.1)
        feedback_bonus = (avg_feedback - 3.0) * 0.5  # Neutral at 3.0 stars
        referral_bonus = min(3.0, referral_count * self.REFERRAL_WEIGHT)

        # 2. Raw Score Calculation
        new_score = current_score + attendance_bonus + feedback_bonus + referral_bonus

        # 3. Time Decay (Entropy)
        # Reputation must be maintained through presence.
        decay_factor = (1 - self.DECAY_RATE) ** months_inactive
        final_score = new_score * decay_factor

        # 4. Clamping
        return max(0.0, min(self.MAX_SCORE, final_score))

    def process_incident(self, current_score: float, severity: str) -> float:
        """
        Penalty system for behavioral violations.
        """
        penalties = {
            "phone_usage": 1.0,      # Visible phone in phone-free zone
            "transactional": 0.5,    # Reported for aggressive selling
            "safety_violation": 5.0, # Major breach of community trust
            "no_show": 2.0           # Cancelling last minute without valid reason
        }
        
        penalty = penalties.get(severity, 0.0)
        return max(0.0, current_score - penalty)

# Example logic flow
if __name__ == "__main__":
    rep_sys = ConclaveReputationSystem()
    
    # Member A: High engagement, good feedback
    score_a = rep_sys.calculate_new_score(
        current_score=5.0,
        attendance_streak=5,
        avg_feedback=4.8,
        referral_count=2,
        months_inactive=0
    )
    print(f"Member A New Score: {score_a:.2f}")

    # Member B: Inactive for 6 months
    score_b = rep_sys.calculate_new_score(
        current_score=8.0,
        attendance_streak=0,
        avg_feedback=3.0,
        referral_count=0,
        months_inactive=6
    )
    print(f"Member B New Score (Post-Decay): {score_b:.2f}")

    # Member C: Incident penalty
    score_c = rep_sys.process_incident(7.5, "phone_usage")
    print(f"Member C Score (Post-Incident): {score_c:.2f}")
