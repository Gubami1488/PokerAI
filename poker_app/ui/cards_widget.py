# README: Виджет для отображения игральных карт.

from PyQt6.QtWidgets import QLabel
from PyQt6.QtCore import Qt

class CardWidget(QLabel):
    """Виджет игральной карты."""

    SIZE_SMALL = (40, 58)   # Общие карты, карты ИИ
    SIZE_MEDIUM = (36, 52)  # Шоудаун
    SIZE_LARGE = (50, 72)   # Карты игрока

    def __init__(self, card_str: str = None, hidden: bool = False,
                 size: tuple = None, parent=None):
        super().__init__(parent)
        self.size = size or self.SIZE_SMALL
        self.setFixedSize(*self.size)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if hidden:
            self._show_back()
        elif card_str:
            self.set_card(card_str)
        else:
            self.setText("")
            self.setStyleSheet("background: transparent;")

    def _show_back(self):
        """Рубашка карты — синяя по спецификации."""
        self.setText("")
        self.setStyleSheet(f"""
            background-color: #1a3a6e;
            border: 1px solid #2255aa;
            border-radius: 4px;
        """)

    def set_card(self, card_str: str):
        """card_str в формате RLCard: 'D9', 'SA'"""
        suit_symbols = {'S': '♠', 'H': '♥', 'D': '♦', 'C': '♣'}
        suit = card_str[0]
        rank = card_str[1]
        rank_display = '10' if rank == 'T' else rank
        symbol = suit_symbols.get(suit, suit)
        color = "#c0392b" if suit in ['H', 'D'] else "#1a1a2e"

        font_main = 14 if self.size == self.SIZE_LARGE else 12
        font_suit = 13 if self.size == self.SIZE_LARGE else 11

        self.setText(f"{rank_display}\n{symbol}")
        self.setStyleSheet(f"""
            background-color: #ffffff;
            border: 0.5px solid #cccccc;
            border-radius: 4px;
            color: {color};
            font-size: {font_main}px;
            font-weight: 500;
            font-family: 'Segoe UI', Arial;
            padding: 2px;
        """)
