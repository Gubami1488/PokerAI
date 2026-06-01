# README: Смешанный стиль на базе NFSP.

from rlcard.agents import NFSPAgent
from poker_app.agents.base_agent import PokerBaseAgent
from poker_app.agents.personalities import AGENT_PERSONALITIES

class NFSPPokerAgent(PokerBaseAgent):
    def __init__(self, agent_id: int, num_actions: int, state_shape: list):
        rl_agent = NFSPAgent(
            num_actions=num_actions,
            state_shape=state_shape,
            hidden_layers_sizes=[128, 128],
            q_mlp_layers=[128, 128]
        )
        personality = AGENT_PERSONALITIES.get(agent_id, AGENT_PERSONALITIES[3])
        super().__init__(agent_id, rl_agent, personality)
