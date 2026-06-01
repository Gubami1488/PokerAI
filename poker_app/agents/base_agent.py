# README: Базовый класс для всех типов ИИ-агентов.

import random
from typing import Dict, Any, Tuple, List

class PokerBaseAgent:
    """
    Базовый класс для обёртки агентов RLCard с учетом личностей.
    """
    def __init__(self, agent_id: int, rl_agent: Any, personality: Dict[str, Any]):
        self.agent_id = agent_id
        self.agent = rl_agent
        self.personality = personality
        self.name = personality.get("name", f"Agent {agent_id}")
        self.aggression_factor = personality.get("aggression_factor", 1.0)
        self.bluff_frequency = personality.get("bluff_frequency", 0.1)

    def step(self, state: Dict[str, Any]) -> int:
        """Принимает решение на основе состояния игры и личности."""
        legal_actions = list(state['legal_actions'].keys())
        
        # Получаем стандартное действие от RL-агента
        action = self.agent.step(state)
        
        # Модификация логики на основе личности
        # 1. Блеф (если агент склонен к блефу и действие было Fold)
        if action == 0 and random.random() < self.bluff_frequency:
            # Пытаемся заменить Fold на Raise или Call
            better_actions = [a for a in legal_actions if a > 0]
            if better_actions:
                action = random.choice(better_actions)
        
        # 2. Агрессия (если агент агрессивный, он чаще выбирает Raise вместо Call)
        if action == 1 and 3 in legal_actions: # Если выбрал Call, но можно Raise
            if random.random() < (self.aggression_factor - 1.0):
                action = 3
        
        # 3. Осторожность (если агент "Скала", он может сбросить даже среднюю руку)
        if self.aggression_factor < 0.8 and action > 1:
            if random.random() < (1.0 - self.aggression_factor):
                if 0 in legal_actions: action = 0
                elif 1 in legal_actions: action = 1

        return action

    def eval_step(self, state: Dict[str, Any]) -> Tuple[int, Dict[str, Any]]:
        """Для совместимости с интерфейсом оценки."""
        return self.agent.eval_step(state)
