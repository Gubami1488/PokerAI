# README: Агрессивный агент на базе DQN.

from rlcard.agents import DQNAgent
from poker_app.agents.base_agent import PokerBaseAgent
from poker_app.agents.personalities import AGENT_PERSONALITIES

class DQNPokerAgent(PokerBaseAgent):
    def __init__(self, agent_id: int, num_actions: int, state_shape: list):
        rl_agent = DQNAgent(
            num_actions=num_actions,
            state_shape=state_shape,
            mlp_layers=[128, 128]
        )
        personality = AGENT_PERSONALITIES.get(agent_id, AGENT_PERSONALITIES[1])
        super().__init__(agent_id, rl_agent, personality)
