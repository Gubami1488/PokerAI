# README: Скрипт для дообучения агентов через self-play.

import os
import sys
import argparse
import torch

# Добавляем корень проекта в пути поиска модулей
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root_dir not in sys.path:
    sys.path.append(root_dir)

import rlcard
from rlcard.agents import DQNAgent, RandomAgent
from rlcard.utils import set_seed, tournament, Logger, reorganize

def train(args):
    # Создаем среду
    env = rlcard.make('no-limit-holdem', config={'game_num_players': 6, 'seed': args.seed})
    
    # Инициализируем агента (Ученик)
    agent = DQNAgent(
        num_actions=env.num_actions,
        state_shape=env.state_shape[0],
        mlp_layers=[128, 128],
        device=torch.device('cuda' if torch.cuda.is_available() else 'cpu'),
        save_path=args.save_dir,
        save_every=args.save_every
    )
    
    # Оппоненты - другие агенты или копии себя
    agents = [agent]
    for _ in range(1, env.num_players):
        agents.append(RandomAgent(num_actions=env.num_actions))
    
    env.set_agents(agents)

    # Логгер
    logger = Logger(args.log_dir)

    print(f"Начало обучения на {args.episodes} эпизодов...")
    
    for episode in range(args.episodes):
        # Генерируем данные из игры
        trajectories, payoffs = env.run(is_training=True)
        
        # Переорганизуем данные для обучения
        trajectories = reorganize(trajectories, payoffs)
        
        # Обучаем агента
        for ts in trajectories[0]:
            agent.feed(ts)
            
        if episode % 100 == 0:
            print(f"Эпизод {episode}/{args.episodes}, Выигрыш: {payoffs[0]}")
            logger.log_performance(episode, payoffs[0])

    # Сохраняем финальную модель
    model_path = os.path.join(args.save_dir, 'agent5_checkpoint.pt')
    torch.save(agent.get_state_dict(), model_path)
    print(f"Обучение завершено. Модель сохранена в {model_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--episodes', type=int, default=1000)
    parser.add_argument('--save-every', type=int, default=500)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--save-dir', type=str, default='models/')
    parser.add_argument('--log-dir', type=str, default='logs/')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.save_dir): os.makedirs(args.save_dir)
    if not os.path.exists(args.log_dir): os.makedirs(args.log_dir)
    
    train(args)
