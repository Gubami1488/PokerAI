# Тестовый скрипт: проверяет весь функционал приложения без GUI

import sys
import os

# Добавляем корень проекта в пути поиска модулей
root_dir = os.path.dirname(os.path.abspath(__file__))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

# Используем виртуальный экран Qt (не требует реального монитора)
os.environ['QT_QPA_PLATFORM'] = 'offscreen'

import traceback

def test_module_imports():
    """Проверяет, что все модули импортируются без ошибок."""
    print("1. Тест импортов модулей...")
    try:
        from poker_app.game.engine import PokerEngine
        from poker_app.game.advisor import PokerAdvisor
        from poker_app.game.hand_evaluator import evaluate_hand, get_hand_name
        from poker_app.game.hand_history import HandHistory
        from poker_app.game.player import HumanPlayer
        from poker_app.agents.base_agent import PokerBaseAgent
        from poker_app.agents.dqn_agent import DQNPokerAgent
        from poker_app.agents.cfr_agent import CFRPokerAgent
        from poker_app.agents.nfsp_agent import NFSPPokerAgent
        from poker_app.agents.personalities import AGENT_PERSONALITIES
        from poker_app.stats.tracker import StatsTracker
        from poker_app.ui.cards_widget import CardWidget
        from poker_app.ui.table_widget import PokerTableWindow
        print("   OK - Все модули импортированы")
        return True
    except Exception as e:
        print(f"   FAIL - Ошибка импорта: {e}")
        traceback.print_exc()
        return False

def test_hand_evaluator():
    """Проверяет оценщик покерных рук."""
    print("2. Тест оценщика рук...")
    try:
        from poker_app.game.hand_evaluator import evaluate_hand, get_hand_name
        
        # Каре
        cat, ranks = evaluate_hand(['SA', 'HA', 'DA', 'CA', 'SK'])
        assert cat == 7, f"Expected 7 (Каре), got {cat}"
        assert get_hand_name(cat) == "Каре"
        
        # Стрит-флеш
        cat, ranks = evaluate_hand(['SA', 'SK', 'SQ', 'SJ', 'ST'])
        assert cat == 8, f"Expected 8 (Стрит-флеш), got {cat}"
        
        # Флеш
        cat, ranks = evaluate_hand(['SA', 'S3', 'S7', 'SJ', 'S9'])
        assert cat == 5, f"Expected 5 (Флеш), got {cat}"
        
        # Пара
        cat, ranks = evaluate_hand(['SA', 'HA', 'D4', 'C7', 'S9'])
        assert cat == 1, f"Expected 1 (Пара), got {cat}"
        
        # Старшая карта
        cat, ranks = evaluate_hand(['SA', 'H4', 'D7', 'C9', 'SQ'])
        assert cat == 0, f"Expected 0 (Старшая карта), got {cat}"
        
        # Фулл-хаус
        cat, ranks = evaluate_hand(['SA', 'HA', 'DA', 'CK', 'HK'])
        assert cat == 6, f"Expected 6 (Фулл-хаус), got {cat}"
        
        # Стрит (колесо A-2-3-4-5)
        cat, ranks = evaluate_hand(['SA', 'H2', 'D3', 'C4', 'S5'])
        assert cat == 4, f"Expected 4 (Стрит), got {cat}"
        
        # 7 карт (Тexas Hold'em на ривере)
        cat, ranks = evaluate_hand(['SA', 'HA', 'DA', 'CA', 'SK', 'HQ', 'DJ'])
        assert cat == 7, f"Expected 7 (Каре из 7 карт), got {cat}"
        
        print("   OK - Оценщик рук работает корректно")
        return True
    except Exception as e:
        print(f"   FAIL - Ошибка оценщика: {e}")
        traceback.print_exc()
        return False

def test_engine():
    """Проверяет игровой движок RLCard."""
    print("3. Тест игрового движка...")
    try:
        from poker_app.game.engine import PokerEngine
        from rlcard.agents import RandomAgent
        
        engine = PokerEngine(num_players=6)
        assert engine.num_players == 6
        assert engine.env.num_players == 6
        
        agents = [RandomAgent(num_actions=engine.env.num_actions) for _ in range(6)]
        engine.set_agents(agents)
        
        state, player_id = engine.reset()
        assert state is not None
        assert player_id is not None
        assert 0 <= player_id < 6
        
        # Проверяем perfect_information
        perf = engine.get_perfect_information()
        assert 'dealer_id' in perf, "dealer_id отсутствует в perfect_information"
        assert 'hand_cards' in perf
        assert len(perf['hand_cards']) == 6
        
        # Проверяем legal_actions
        legal = engine.legal_actions
        assert len(legal) > 0
        
        # Делаем ход
        action = legal[0]
        state2, player2 = engine.step(action)
        assert state2 is not None
        
        # Играем полную раздачу
        engine.reset()
        while not engine.is_game_over:
            legal = engine.legal_actions
            action = legal[0]
            state, player_id = engine.step(action)
        
        payoffs = engine.get_payoffs()
        assert len(payoffs) == 6
        
        print("   OK - Движок работает корректно")
        return True
    except Exception as e:
        print(f"   FAIL - Ошибка движка: {e}")
        traceback.print_exc()
        return False

def test_advisor():
    """Проверяет советник."""
    print("4. Тест советника...")
    try:
        from poker_app.game.advisor import PokerAdvisor
        
        advisor = PokerAdvisor(num_simulations=50)  # Мало симуляций для скорости
        
        # Equity с сильной рукой
        equity = advisor.calculate_equity(['SA', 'HA'], [], 5)
        assert 0.3 < equity < 1.0, f"AA equity should be high, got {equity}"
        
        # Equity со слабой рукой
        equity = advisor.calculate_equity(['S2', 'H7'], [], 5)
        assert 0.0 < equity < 0.5, f"72o equity should be low, got {equity}"
        
        # Рекомендация
        advice = advisor.get_advice(0.6, 100, 20, 0, 5, ['SA', 'HA'])
        assert len(advice) > 0
        
        advice = advisor.get_advice(0.1, 100, 80, 0, 0, ['S2', 'H7'])
        assert "убыточен" in advice or "Fold" in advice or "слабая" in advice.lower()
        
        print("   OK - Советник работает корректно")
        return True
    except Exception as e:
        print(f"   FAIL - Ошибка советника: {e}")
        traceback.print_exc()
        return False

def test_agents():
    """Проверяет ИИ-агентов."""
    print("5. Тест ИИ-агентов...")
    try:
        from poker_app.game.engine import PokerEngine
        from poker_app.agents.dqn_agent import DQNPokerAgent
        from poker_app.agents.cfr_agent import CFRPokerAgent
        from poker_app.agents.nfsp_agent import NFSPPokerAgent
        from rlcard.agents import RandomAgent
        
        engine = PokerEngine(num_players=6)
        
        agents = [
            RandomAgent(num_actions=engine.env.num_actions),
            DQNPokerAgent(1, engine.env.num_actions, engine.env.state_shape[0]),
            CFRPokerAgent(2, engine.env),
            NFSPPokerAgent(3, engine.env.num_actions, engine.env.state_shape[0]),
            DQNPokerAgent(4, engine.env.num_actions, engine.env.state_shape[0]),
            DQNPokerAgent(5, engine.env.num_actions, engine.env.state_shape[0]),
        ]
        engine.set_agents(agents)
        
        # Проверяем имена
        assert agents[1].name == "Акула"
        assert agents[2].name == "Скала"
        assert agents[3].name == "Хаос"
        assert agents[4].name == "Математик"
        assert agents[5].name == "Ученик"
        
        # Играем раздачу
        state, player_id = engine.reset()
        while not engine.is_game_over:
            legal = engine.legal_actions
            if not legal:
                break
            action = legal[0]
            state, player_id = engine.step(action)
        
        print("   OK - Агенты работают корректно")
        return True
    except Exception as e:
        print(f"   FAIL - Ошибка агентов: {e}")
        traceback.print_exc()
        return False

def test_gui():
    """Проверяет GUI в offscreen режиме."""
    print("6. Тест GUI (offscreen)...")
    try:
        from PyQt6.QtWidgets import QApplication
        from poker_app.game.engine import PokerEngine
        from poker_app.agents.dqn_agent import DQNPokerAgent
        from poker_app.agents.cfr_agent import CFRPokerAgent
        from poker_app.agents.nfsp_agent import NFSPPokerAgent
        from poker_app.ui.table_widget import PokerTableWindow
        from rlcard.agents import RandomAgent
        
        app = QApplication.instance() or QApplication(sys.argv)
        
        engine = PokerEngine(num_players=6)
        agents = [
            RandomAgent(num_actions=engine.env.num_actions),
            DQNPokerAgent(1, engine.env.num_actions, engine.env.state_shape[0]),
            CFRPokerAgent(2, engine.env),
            NFSPPokerAgent(3, engine.env.num_actions, engine.env.state_shape[0]),
            DQNPokerAgent(4, engine.env.num_actions, engine.env.state_shape[0]),
            DQNPokerAgent(5, engine.env.num_actions, engine.env.state_shape[0]),
        ]
        engine.set_agents(agents)
        
        # Создаем окно
        window = PokerTableWindow(engine)
        assert window is not None
        
        # Проверяем, что виджеты созданы
        assert hasattr(window, 'advisor_panel'), "advisor_panel не создан"
        assert hasattr(window, 'log_panel'), "log_panel не создан"
        assert hasattr(window, 'action_panel'), "action_panel не создан"
        assert hasattr(window.action_panel, 'btn_fold'), "btn_fold не создан"
        assert hasattr(window.action_panel, 'btn_call'), "btn_call не создан"
        assert hasattr(window.action_panel, 'btn_raise'), "btn_raise не создан"
        assert hasattr(window.action_panel, 'btn_allin'), "btn_allin не создан"
        assert len(window.player_blocks) == 6, f"Ожидается 6 блоков игроков, получено {len(window.player_blocks)}"
        
        # Симулируем несколько ходов
        for _ in range(5):
            if engine.is_game_over:
                break
            legal = engine.legal_actions
            if legal:
                state, player_id = engine.step(legal[0])
                window.update_ui(state, player_id)
        
        print("   OK - GUI работает корректно")
        return True
    except Exception as e:
        print(f"   FAIL - Ошибка GUI: {e}")
        traceback.print_exc()
        return False

def test_full_game():
    """Симулирует полную игру до конца."""
    print("7. Тест полной игры...")
    try:
        from PyQt6.QtWidgets import QApplication
        from poker_app.game.engine import PokerEngine
        from poker_app.agents.dqn_agent import DQNPokerAgent
        from poker_app.agents.cfr_agent import CFRPokerAgent
        from poker_app.agents.nfsp_agent import NFSPPokerAgent
        from poker_app.ui.table_widget import PokerTableWindow
        from rlcard.agents import RandomAgent
        
        app = QApplication.instance() or QApplication(sys.argv)
        
        engine = PokerEngine(num_players=6)
        agents = [
            RandomAgent(num_actions=engine.env.num_actions),
            DQNPokerAgent(1, engine.env.num_actions, engine.env.state_shape[0]),
            CFRPokerAgent(2, engine.env),
            NFSPPokerAgent(3, engine.env.num_actions, engine.env.state_shape[0]),
            DQNPokerAgent(4, engine.env.num_actions, engine.env.state_shape[0]),
            DQNPokerAgent(5, engine.env.num_actions, engine.env.state_shape[0]),
        ]
        engine.set_agents(agents)
        
        window = PokerTableWindow(engine)
        
        # Играем до конца через AI
        max_steps = 200
        step = 0
        while not engine.is_game_over and step < max_steps:
            current_player = engine.current_player_id
            agent = engine.agents[current_player]
            action = agent.step(engine.current_state)
            state, next_player = engine.step(action)
            window.update_ui(state, next_player)
            step += 1
        
        assert engine.is_game_over, f"Игра не завершилась за {max_steps} шагов"
        
        # Тестируем handle_game_over
        window.handle_game_over()
        
        # Тестируем restart
        window.restart()
        
        print("   OK - Полная игра прошла успешно")
        return True
    except Exception as e:
        print(f"   FAIL - Ошибка полной игры: {e}")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("  ТЕСТИРОВАНИЕ ПОКЕРИИ")
    print("=" * 50)
    
    results = []
    results.append(test_module_imports())
    results.append(test_hand_evaluator())
    results.append(test_engine())
    results.append(test_advisor())
    results.append(test_agents())
    results.append(test_gui())
    results.append(test_full_game())
    
    print("\n" + "=" * 50)
    passed = sum(results)
    total = len(results)
    print(f"  РЕЗУЛЬТАТ: {passed}/{total} тестов пройдено")
    if passed == total:
        print("  ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")
    else:
        print(f"  {total - passed} тест(ов) НЕ ПРОЙДЕНЫ")
    print("=" * 50)
