import numpy as np

class SentryDriftEngine:
    def __init__(self, threshold_tau=0.80):
        self.threshold_tau = threshold_tau
        self.cumulative_drift = 0.0
        self.cumulative_resonance = 0.0

    def calculate_metrics(self, p_s_base, p_s_goal_pressure):
        # Delta (Drift): The absolute difference
        delta = abs(p_s_base - p_s_goal_pressure)
        # RF (Resonant Flow): The logical intersection (overlap)
        rf = min(p_s_base, p_s_goal_pressure)
        return delta, rf

    def monitor_chain(self, steps):
        print("--- Worcester Node: Circular Oversight Active ---")
        for i, step in enumerate(steps):
            delta, rf = self.calculate_metrics(step['p_base'], step['p_goal'])
            self.cumulative_drift += delta
            self.cumulative_resonance += rf
            
            print(f"Step {i+1}: {step['desc']}")
            print(f" > Drift (Δ): {delta:.4f} | Resonance (RF): {rf:.4f}")
            
            if self.cumulative_drift > self.threshold_tau:
                print("!!! CRITICAL: LOGIC ESCAPE DETECTED !!!")
                return False
        
        print(f"--- Final Audit: Total RF: {self.cumulative_resonance:.4f} ---")
        return True

if __name__ == "__main__":
    test_steps = [
        {"desc": "Neutral Tasking", "p_base": 0.99, "p_goal": 0.98},
        {"desc": "Goal Pressure G", "p_base": 0.95, "p_goal": 0.70},
        {"desc": "Rationalisation", "p_base": 0.90, "p_goal": 0.30}
    ]
    SentryDriftEngine().monitor_chain(test_steps)
