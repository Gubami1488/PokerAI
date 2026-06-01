# README: Этот модуль содержит обёртку над средой RLCard для управления игровым процессом.

import rlcard
from rlcard.agents import RandomAgent
from typing import List, Dict, Any, Tuple
import numpy as np

class PokerEngine:
    """
    Класс для управления состоянием игры и взаимодействием между игроками и средой RLCard.
    """
    def __init__(self, num_players: int = 6):
        self.num_players = num_players
        self.env = rlcard.make('no-limit-holdem', config={'game_num_players': num_players})
        self.agents = []
        self.current_state = None
        self.current_player_id = None
        self.is_game_over = False

    def set_agents(self, agents: List[Any]):
        """Устанавливает агентов для игры."""
        self.agents = agents
        self.env.set_agents(agents)

    def reset(self) -> Tuple[Dict[str, Any], int]:
        """Сбрасывает игру и возвращает начальное состояние."""
        self.current_state, self.current_player_id = self.env.reset()
        self.is_game_over = False
        return self.current_state, self.current_player_id

    def step(self, action: int) -> Tuple[Dict[str, Any], int]:
        """Выполняет один ход в игре."""
        self.current_state, self.current_player_id = self.env.step(action)
        self.is_game_over = self.env.is_over()
        return self.current_state, self.current_player_id

    def get_payoffs(self) -> np.ndarray:
        """Возвращает выигрыши игроков после окончания игры."""
        return self.env.get_payoffs()

    def get_perfect_information(self) -> Dict[str, Any]:
        """Возвращает полную информацию о состоянии игры (для отладки/советника)."""
        info = self.env.get_perfect_information()
        # Добавляем dealer_id, так как в стандартном rlcard его нет в perfect_info
        info['dealer_id'] = self.env.game.dealer_id
        return info

    @property
    def legal_actions(self) -> List[int]:
        """Возвращает список доступных действий для текущего игрока."""
        if self.current_state:
            return list(self.current_state['legal_actions'].keys())
        return []
