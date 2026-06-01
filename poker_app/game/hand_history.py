# README: Запись и анализ истории сыгранных рук.

import json
from datetime import datetime
from typing import List, Dict, Any

class HandHistory:
    def __init__(self):
        self.history = []

    def record_hand(self, hand_data: Dict[str, Any]):
        hand_data['timestamp'] = datetime.now().isoformat()
        self.history.append(hand_data)

    def save_to_file(self, filename: str):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)
