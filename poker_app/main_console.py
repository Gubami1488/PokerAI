# README: Основной файл для запуска консольной версии игры.

import sys
import os

# Добавляем корень проекта в пути поиска модулей
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root_dir not in sys.path:
    sys.path.append(root_dir)

import rlcard
from rlcard.agents import DQNAgent, CFRAgent, NFSPAgent, RandomAgent
from poker_app.game.engine import PokerEngine
from poker_app.game.player import HumanPlayer

def main():
    print("Добро пожаловать в ПокерИИ!")
    
    num_players = 6
    engine = PokerEngine(num_players=num_players)
    
    # Инициализация агентов
    # Для MVP используем RandomAgent или базовые версии, 
    # так как обучение требует времени и данных.
    
    # 0-й игрок - Человек
    human = HumanPlayer(player_id=0, num_actions=engine.env.num_actions)
    
    # Остальные 5 - ИИ
    # RLCard требует, чтобы агенты были инициализированы правильно
    agents = [human]
    
    # Для MVP создадим 5 случайных агентов, 
    # позже заменим их на специализированные из poker_app/agents/
    for i in range(1, num_players):
        agents.append(RandomAgent(num_actions=engine.env.num_actions))
    
    engine.set_agents(agents)
    
    print("Начинаем игру...")
    
    state, current_player_id = engine.reset()
    
    while not engine.is_game_over:
        if current_player_id == 0:
            # Ход человека
            action, _ = human.eval_step(state)
        else:
            # Ход ИИ
            action = agents[current_player_id].step(state)
            # Вывод хода ИИ в консоль
            action_name = engine.env.actions(action).name
            print(f"Игрок {current_player_id} выбирает: {action_name}")
            
        state, current_player_id = engine.step(action)
    
    # Конец игры
    payoffs = engine.get_payoffs()
    print("\n--- Игра окончена ---")
    for i, payoff in enumerate(payoffs):
        name = "Вы" if i == 0 else f"Игрок {i}"
        print(f"{name}: {payoff}")

if __name__ == "__main__":
    main()
