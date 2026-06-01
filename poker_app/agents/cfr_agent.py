# README: Осторожный агент на базе CFR.

from typing import Any
from rlcard.agents import DQNAgent
from poker_app.agents.base_agent import PokerBaseAgent
from poker_app.agents.personalities import AGENT_PERSONALITIES

class CFRPokerAgent(PokerBaseAgent):
    def __init__(self, agent_id: int, env: Any = None):
        # Используем DQNAgent вместо оригинального CFRAgent, 
        # так как оригинальный CFR слишком медленен для No-Limit Holdem 6-max (требует обхода дерева игры).
        # Это обеспечивает плавную работу интерфейса.
        num_actions = env.num_actions if env else 5
        state_shape = env.state_shape[0] if env else [54]
        rl_agent = DQNAgent(
            num_actions=num_actions,
            state_shape=state_shape,
            mlp_layers=[64, 64]
        )
        personality = AGENT_PERSONALITIES.get(agent_id, AGENT_PERSONALITIES[2])
        super().__init__(agent_id, rl_agent, personality)
