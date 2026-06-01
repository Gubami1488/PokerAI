# README: Этот модуль содержит оценщик покерных рук (Texas Hold'em), который позволяет оценивать силу комбинации из 5-7 карт и сравнивать руки игроков между собой.

from typing import List, Tuple, Dict, Any
import collections

# Маппинг рангов в числовые значения
RANK_MAP = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
    'T': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14
}
REV_RANK_MAP = {v: k for k, v in RANK_MAP.items()}

HAND_NAMES = {
    8: "Стрит-флеш",
    7: "Каре",
    6: "Фулл-хаус",
    5: "Флеш",
    4: "Стрит",
    3: "Тройка",
    2: "Две пары",
    1: "Пара",
    0: "Старшая карта"
}

def parse_card(card_str: str) -> Tuple[int, str]:
    """
    Парсит карту формата 'D9', 'HA', 'S4', 'CT'
    Возвращает (ранг_числом, масть)
    """
    suit = card_str[0]
    rank_char = card_str[1]
    return RANK_MAP[rank_char], suit

def evaluate_5_card_hand(cards_parsed: List[Tuple[int, str]]) -> Tuple[int, List[int]]:
    """
    Оценивает комбинацию ровно из 5 карт.
    Возвращает (категория_комбинации, список_рангов_для_сравнения)
    Категории:
    8 - Straight Flush
    7 - Four of a Kind
    6 - Full House
    5 - Flush
    4 - Straight
    3 - Three of a Kind
    2 - Two Pair
    1 - One Pair
    0 - High Card
    """
    ranks = sorted([r for r, s in cards_parsed], reverse=True)
    suits = [s for r, s in cards_parsed]
    
    is_flush = len(set(suits)) == 1
    
    # Проверка на стрит (включая стрит от Туза до Пятерки: A-2-3-4-5)
    is_straight = False
    straight_high = -1
    
    # Уникальные ранги по убыванию
    unique_ranks = sorted(list(set(ranks)), reverse=True)
    if len(unique_ranks) == 5:
        # Обычный стрит
        if unique_ranks[0] - unique_ranks[4] == 4:
            is_straight = True
            straight_high = unique_ranks[0]
        # Колесо (A-2-3-4-5)
        elif unique_ranks == [14, 5, 4, 3, 2]:
            is_straight = True
            straight_high = 5

    rank_counts = collections.Counter(ranks)
    count_tuples = sorted([(count, rank) for rank, count in rank_counts.items()], reverse=True)
    
    # 1. Straight Flush
    if is_straight and is_flush:
        return 8, [straight_high]
        
    # 2. Four of a Kind
    if count_tuples[0][0] == 4:
        four_rank = count_tuples[0][1]
        kicker = count_tuples[1][1]
        return 7, [four_rank, kicker]
        
    # 3. Full House
    if count_tuples[0][0] == 3 and count_tuples[1][0] == 2:
        three_rank = count_tuples[0][1]
        pair_rank = count_tuples[1][1]
        return 6, [three_rank, pair_rank]
        
    # 4. Flush
    if is_flush:
        return 5, ranks
        
    # 5. Straight
    if is_straight:
        return 4, [straight_high]
        
    # 6. Three of a Kind
    if count_tuples[0][0] == 3:
        three_rank = count_tuples[0][1]
        kickers = [count_tuples[1][1], count_tuples[2][1]]
        return 3, [three_rank] + sorted(kickers, reverse=True)
        
    # 7. Two Pair
    if count_tuples[0][0] == 2 and count_tuples[1][0] == 2:
        pair1 = count_tuples[0][1]
        pair2 = count_tuples[1][1]
        kicker = count_tuples[2][1]
        # Гарантируем, что пары отсортированы по силе
        pairs = sorted([pair1, pair2], reverse=True)
        return 2, pairs + [kicker]
        
    # 8. One Pair
    if count_tuples[0][0] == 2:
        pair_rank = count_tuples[0][1]
        kickers = [count_tuples[1][1], count_tuples[2][1], count_tuples[3][1]]
        return 1, [pair_rank] + sorted(kickers, reverse=True)
        
    # 9. High Card
    return 0, ranks

def evaluate_hand(card_strs: List[str]) -> Tuple[int, List[int]]:
    """
    Оценивает лучшую комбинацию из 5-7 карт.
    Возвращает (категория, список_рангов_для_сравнения)
    """
    parsed = [parse_card(c) for c in card_strs]
    
    if len(parsed) < 5:
        # Если карт меньше 5 (например, префлоп/флоп), оцениваем просто по рангам
        ranks = sorted([r for r, s in parsed], reverse=True)
        return 0, ranks
        
    # Перебираем все возможные комбинации по 5 карт из доступных 5-7
    import itertools
    best_category = -1
    best_ranks = []
    
    for combo in itertools.combinations(parsed, 5):
        category, ranks = evaluate_5_card_hand(list(combo))
        if category > best_category:
            best_category = category
            best_ranks = ranks
        elif category == best_category:
            if ranks > best_ranks:
                best_ranks = ranks
                
    return best_category, best_ranks

def get_hand_name(category: int) -> str:
    return HAND_NAMES.get(category, "Неизвестная комбинация")
