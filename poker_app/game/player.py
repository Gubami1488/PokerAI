# README: Этот модуль описывает игрока-человека и его взаимодействие с консолью/UI.

from typing import List, Dict, Any, Tuple

class HumanPlayer:
    """
    Класс игрока-человека. Содержит логику выбора действий через ввод пользователя.
    """
    def __init__(self, player_id: int, num_actions: int):
        self.player_id = player_id
        self.num_actions = num_actions
        self.use_raw_action = False # RLCard использует ID действий

    def eval_step(self, state: Dict[str, Any]) -> Tuple[int, Dict[str, Any]]:
        """
        Вызывается движком, когда наступает ход человека.
        Ожидает ввода действия из консоли.
        """
        print(f"\n--- Ход игрока {self.player_id} (Вы) ---")
        print(f"Ваши карты: {state['raw_obs']['hand']}")
        print(f"Карты на столе: {state['raw_obs']['public_cards']}")
        print(f"Ваш стек: {state['raw_obs']['stakes'][self.player_id]}")
        print(f"Банк: {state['raw_obs']['pot']}")
        
        legal_actions = state['raw_legal_actions']
        action_map = {a.value: a.name for a in legal_actions}
        
        print("Доступные действия:")
        for action_id, action_name in action_map.items():
            print(f"  {action_id}: {action_name}")
            
        while True:
            try:
                choice = int(input("Введите ID действия: "))
                if choice in action_map:
                    return choice, {}
                else:
                    print("Недопустимый ID. Попробуйте еще раз.")
            except ValueError:
                print("Пожалуйста, введите число.")

    def step(self, state: Dict[str, Any]) -> int:
        """Для совместимости с env.run()"""
        action, _ = self.eval_step(state)
        return action
