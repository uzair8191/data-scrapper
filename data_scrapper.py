class SoccerAgent:
    """
    PEAS Based Soccer Agent
    P = Performance
    E = Environment
    A = Actuators
    S = Sensors
    """

    def __init__(self, name="Agent"):
        self.name = name
        print(f"{self.name} PEAS Agent initialized.")

    def perceive(self, ball_position, opponent_near, teammate_open, goal_open):
        print(f"\n{self.name} perceiving environment...")
        perceived_states = {
            "ball_position": ball_position,
            "opponent_near": opponent_near,
            "teammate_open": teammate_open,
            "goal_open": goal_open
        }
        print("Perceived States:", perceived_states)
        return perceived_states

    # Decision Making
    def decide_action(self, perceived_states):
        print(f"{self.name} deciding action...")
        if perceived_states["ball_position"] == "close" and perceived_states["goal_open"]:
            return "Kick towards goal"
        elif perceived_states["opponent_near"] and perceived_states["teammate_open"]:
            return "Pass to teammate"
        elif perceived_states["opponent_near"]:
            return "Dribble away from opponent"
        elif perceived_states["ball_position"] == "far":
            return "Move towards ball"
        else:
            return "Maintain position"
    def act(self, action):
        print(f"{self.name} performs action: {action}")
agent = SoccerAgent("Striker")
print("\n--- Scenario 1: Ball close, goal open ---")
s1 = agent.perceive("close", False, False, True)
a1 = agent.decide_action(s1)
agent.act(a1)
print("\n--- Scenario 2: Opponent near, teammate open ---")
s2 = agent.perceive("close", True, True, False)
a2 = agent.decide_action(s2)
agent.act(a2)
print("\n--- Scenario 3: Ball far ---")
s3 = agent.perceive("far", False, False, False)
a3 = agent.decide_action(s3)
agent.act(a3
print("\n--- Scenario 4: Opponent near, no support ---")
s4 = agent.perceive("close", True, False, False)
a4 = agent.decide_action(s4)
agent.act(a4)
print("\n--- Scenario 5: Opponent near, teammate & goal open ---")
s5 = agent.perceive("close", True, True, True)
a5 = agent.decide_action(s5)
agent.act(a5)
print("\nSimulation Completed.")
