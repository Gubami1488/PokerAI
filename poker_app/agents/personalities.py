# README: Этот модуль описывает личности ИИ-агентов, их имена, описания и параметры поведения.

AGENT_PERSONALITIES = {
    1: {
        "name": "Акула",
        "description": "Агрессивный стиль, часто делает большие ставки и рейзы.",
        "style": "aggressive",
        "bluff_frequency": 0.25,
        "aggression_factor": 1.5,
    },
    2: {
        "name": "Скала",
        "description": "Очень осторожный стиль, играет только сильные комбинации.",
        "style": "tight",
        "bluff_frequency": 0.05,
        "aggression_factor": 0.6,
    },
    3: {
        "name": "Хаос",
        "description": "Непредсказуемый стиль, совершает случайные и неожиданные действия.",
        "style": "loose_aggressive",
        "bluff_frequency": 0.4,
        "aggression_factor": 1.1,
    },
    4: {
        "name": "Математик",
        "description": "Рассчитывает шансы банка (pot odds) и силу руки (equity).",
        "style": "analytical",
        "bluff_frequency": 0.1,
        "aggression_factor": 1.0,
    },
    5: {
        "name": "Ученик",
        "description": "Обучаемый агент. Накапливает опыт и улучшает свою игру со временем.",
        "style": "adaptive",
        "bluff_frequency": 0.15,
        "aggression_factor": 0.9,
    }
}
