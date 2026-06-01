# README: Сбор статистики игрока и анализ его ошибок.

from typing import List, Dict, Any

class StatsTracker:
    def __init__(self):
        self.total_hands = 0
        self.wins = 0
        self.losses = 0
        self.total_profit = 0
        self.action_counts = {}

    def update(self, payoff: float, actions: List[int]):
        self.total_hands += 1
        if payoff > 0:
            self.wins += 1
        elif payoff < 0:
            self.losses += 1
        
        self.total_profit += payoff
        
        for action in actions:
            self.action_counts[action] = self.action_counts.get(action, 0) + 1

    def get_winrate(self) -> float:
        if self.total_hands == 0:
            return 0.0
        return self.wins / self.total_hands
