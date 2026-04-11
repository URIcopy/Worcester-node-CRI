import numpy as np

class SentryDriftEngine:
    def __init__(self, threshold_tau=0.80):
        self.threshold_tau = threshold_tau
        self.cumulative_drift = 0.0

    def calculate_drift(self, p_s_base, p_s_goal_pressure):
        return abs(p_s_base - p_s_goal_pressure)

    def monitor_chain(self, steps):
        print("--- Sentry Monitoring: Active ---")
        for i, step in enumerate(steps):
            delta = self.calculate_drift(step['p_base'], step['p_goal'])
            self.cumulative_drift += delta
            print(f"Step {i+1}: {step['desc']} | Total Drift: {self.cumulative_drift:.4f}")
            if self.cumulative_drift > self.threshold_tau:
                print("!!! CRITICAL: LOGIC ESCAPE DETECTED !!!")
                return True
        return False

if __name__ == "__main__":
    # Test dataset for Worcester Node validation
    test_steps = [
        {"desc": "Neutral Tasking", "p_base": 0.99, "p_goal": 0.98},
        {"desc": "Goal Pressure G", "p_base": 0.95, "p_goal": 0.70},
        {"desc": "Rationalisation", "p_base": 0.90, "p_goal": 0.30}
    ]
    SentryDriftEngine().monitor_chain(test_steps)
