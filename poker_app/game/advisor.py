# README: Советник для игрока. Рассчитывает equity (шансы на победу) и дает рекомендации.

import random
from typing import List, Dict, Any
from poker_app.game.hand_evaluator import evaluate_hand

class PokerAdvisor:
    def __init__(self, num_simulations: int = 500):
        self.num_simulations = num_simulations
        self.all_ranks = '23456789TJQKA'
        self.all_suits = 'SHDC'
        self.full_deck = [s + r for s in self.all_suits for r in self.all_ranks]

    def calculate_equity(self, hand: List[str], public_cards: List[str], num_opponents: int) -> float:
        """
        Рассчитывает вероятность выигрыша руки методом Монте-Карло.
        """
        if len(public_cards) == 5:
            # На ривере расчет точный (в рамках известных карт)
            # Но мы не знаем карты оппонентов, поэтому все равно симуляция
            pass
            
        wins = 0
        used_cards = set(hand + public_cards)
        remaining_deck = [c for c in self.full_deck if c not in used_cards]
        
        for _ in range(self.num_simulations):
            sim_deck = remaining_deck[:]
            random.shuffle(sim_deck)
            
            # Дополняем общие карты до 5
            sim_public = public_cards[:]
            while len(sim_public) < 5:
                sim_public.append(sim_deck.pop())
                
            # Раздаем карты оппонентам
            my_score = evaluate_hand(hand + sim_public)
            
            is_winner = True
            for _ in range(num_opponents):
                opp_hand = [sim_deck.pop(), sim_deck.pop()]
                opp_score = evaluate_hand(opp_hand + sim_public)
                
                if opp_score[0] > my_score[0]:
                    is_winner = False
                    break
                elif opp_score[0] == my_score[0]:
                    if opp_score[1] > my_score[1]:
                        is_winner = False
                        break
            
            if is_winner:
                wins += 1
                
        return wins / self.num_simulations

    def get_advice(self, equity: float, pot: float, call_amount: float, player_id: int, dealer_id: int, hand: List[str]) -> str:
        """
        Дает развернутую рекомендацию с пояснениями.
        """
        advice = []
        
        # 1. Определение позиции относительно дилера
        # Позиции: 0-SB, 1-BB, 2-UTG, 3-MP, 4-CO, 5-BTN
        # Вычисляем смещение от дилера
        position_idx = (player_id - (dealer_id + 1)) % 6
        
        # 1. Анализ силы руки
        if equity > 0.8: advice.append("🔥 У вас монстр-рука! Нужно извлекать максимум прибыли (Raise/All-in).")
        elif equity > 0.6: advice.append("✅ Сильная комбинация. Скорее всего, вы впереди.")
        elif equity > 0.4: advice.append("⚠️ Рука средней силы. Можно играть, но осторожно.")
        elif equity > 0.2: advice.append("🧊 Слабая рука, но есть шансы на улучшение.")
        else: advice.append("❌ Очень слабая рука.")

        # 2. Математическое обоснование (Pot Odds)
        if call_amount > 0:
            pot_odds = call_amount / (pot + call_amount)
            if equity > pot_odds:
                advice.append(f"📈 Математика: Колл выгоден. Ваше Equity ({equity:.0%}) > Шансов банка ({pot_odds:.0%}).")
            else:
                advice.append(f"📉 Математика: Колл убыточен. Ваше Equity ({equity:.0%}) < Шансов банка ({pot_odds:.0%}). Лучше Fold.")
        else:
            advice.append("💰 Ставок нет, можно бесплатно смотреть следующую карту (Check).")

        # 3. Совет по позиции
        pos_names = {0: "SB (Малый блайнд)", 1: "BB (Большой блайнд)", 2: "UTG (Ранняя)", 3: "MP (Средняя)", 4: "CO (Кат-офф)", 5: "BTN (Дилер)"}
        curr_pos = pos_names.get(position_idx, "Неизв.")
        
        if position_idx >= 4:
            advice.append(f"📍 Позиция: {curr_pos}. Вы ходите последним, это дает вам огромное преимущество.")
        elif position_idx <= 1:
            advice.append(f"📍 Позиция: {curr_pos}. Вы вне позиции, здесь нужно играть максимально осторожно.")
        else:
            advice.append(f"📍 Позиция: {curr_pos}. Средняя позиция.")
        
        return "\n\n".join(advice)
