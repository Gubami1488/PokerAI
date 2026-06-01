# README: Главное окно с покерным столом и элементами управления.
# Верстка соответствует SVG-спецификации poker_ui_svg_prompt.

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTextEdit, QFrame, QSizePolicy
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPainter, QColor, QPen

from poker_app.ui.cards_widget import CardWidget
from poker_app.game.engine import PokerEngine
from poker_app.game.advisor import PokerAdvisor
from poker_app.game.hand_evaluator import evaluate_hand, get_hand_name


class TableWidget(QWidget):
    """Виджет покерного стола с овальной отрисовкой."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(600, 400)
        self.player_blocks = []
        self.player_cards_widget = None
        self.player_combo_label = None

        self.community_cards_widget = QWidget(self)
        h = QHBoxLayout(self.community_cards_widget)
        h.setSpacing(8)
        h.setContentsMargins(0, 0, 0, 0)

        self.pot_label = QLabel("Банк: 0", self)
        self.pot_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.pot_label.setStyleSheet("""
            color: #d4af37;
            font-size: 15px;
            font-weight: 500;
        """)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._update_positions()

    def _update_positions(self):
        w, h = self.width(), self.height()
        if w < 200 or h < 200:
            return
        cx, cy = w // 2, h // 2
        rx, ry = w // 2 - 20, h // 2 - 20

        # Общие карты — по центру
        self.community_cards_widget.setGeometry(cx - 120, cy - 40, 240, 58)

        # Банк ниже карт
        self.pot_label.setGeometry(cx - 100, cy + 25, 200, 40)

        # Блоки игроков по овалу
        if self.player_blocks:
            pos = [
                (cx - 55, cy - ry - 80),                             # 1 вверх
                (cx - int(rx * 0.78) - 55, cy - int(ry * 0.55) - 42),  # 2 вверх-лево
                (cx - int(rx * 0.78) - 55, cy + int(ry * 0.55) - 42),  # 3 низ-лево
                (cx - 55, cy + ry - 70),                             # 4 низ-центр (ТЫ)
                (cx + int(rx * 0.78) - 55, cy + int(ry * 0.55) - 42),  # 5 низ-право
                (cx + int(rx * 0.78) - 55, cy - int(ry * 0.55) - 42),  # 6 вверх-право
            ]
            for i, block in enumerate(self.player_blocks):
                block.move(*pos[i])

        # Карты игрока
        if self.player_cards_widget:
            self.player_cards_widget.setGeometry(cx - 55, cy + ry - 65, 110, 72)
        if self.player_combo_label:
            self.player_combo_label.setGeometry(cx - 60, cy + ry - 5, 120, 18)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w, h = self.width(), self.height()
        cx, cy = w // 2, h // 2
        rx, ry = w // 2 - 10, h // 2 - 10

        painter.setPen(QPen(QColor("#5c3d1e"), 2))
        painter.setBrush(QColor("#3d2008"))
        painter.drawEllipse(cx - rx, cy - ry, rx * 2, ry * 2)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#1e4d1a"))
        painter.drawEllipse(cx - rx + 20, cy - ry + 18,
                            (rx - 20) * 2, (ry - 18) * 2)

        painter.setPen(QPen(QColor("#2d6b27"), 1))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawEllipse(cx - rx + 35, cy - ry + 32,
                            (rx - 35) * 2, (ry - 32) * 2)

        painter.end()


class PlayerBlock(QFrame):
    """Блок игрока 110x85."""

    def __init__(self, name: str, is_human: bool = False, parent=None):
        super().__init__(parent)
        self.setFixedSize(110, 85)
        self._base_style = """
            QFrame {
                background-color: rgba(15, 15, 32, 128);
                border: 1px solid rgba(255, 255, 255, 32);
                border-radius: 6px;
            }
        """
        self.setStyleSheet(self._base_style)

        layout = QVBoxLayout(self)
        layout.setSpacing(2)
        layout.setContentsMargins(8, 4, 4, 4)

        self.name_label = QLabel(name)
        self.name_label.setStyleSheet("font-size: 11px; font-weight: 500; color: #dddddd;")
        layout.addWidget(self.name_label)

        self.role_bet_label = QLabel("")
        self.role_bet_label.setStyleSheet("font-size: 9px; color: #888888;")
        layout.addWidget(self.role_bet_label)

        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(6)
        self.card1 = QLabel("")
        self.card1.setFixedSize(28, 40)
        self.card1.setStyleSheet("background-color: #1a3a6e; border: 1px solid #2255aa; border-radius: 3px;")
        self.card2 = QLabel("")
        self.card2.setFixedSize(28, 40)
        self.card2.setStyleSheet("background-color: #1a3a6e; border: 1px solid #2255aa; border-radius: 3px;")
        cards_layout.addWidget(self.card1)
        cards_layout.addWidget(self.card2)
        layout.addLayout(cards_layout)

        self.stack_label = QLabel("")
        self.stack_label.setStyleSheet("font-size: 11px; font-weight: 500; color: #d4af37;")
        layout.addWidget(self.stack_label)

        self.timer_bar = QLabel(self)
        self.timer_bar.setGeometry(0, 82, 110, 3)
        self.timer_bar.setStyleSheet("background-color: #d4af37; border-radius: 2px;")
        self.timer_bar.hide()

        self.role_chip = QLabel(self)
        self.role_chip.setFixedSize(20, 20)
        self.role_chip.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.role_chip.setStyleSheet("border-radius: 10px; background-color: transparent; font-size: 9px; font-weight: 500;")
        self.role_chip.hide()

    def set_role(self, role: str):
        if not role:
            self.role_chip.hide()
            return
        self.role_chip.show()
        if role == "D":
            self.role_chip.setText("D")
            self.role_chip.setStyleSheet("border-radius: 10px; background-color: #ffffff; border: 1.5px solid #d4af37; color: #1a1a2e; font-size: 10px; font-weight: 500;")
            self.role_chip.move(-10, -10)
        elif role == "SB":
            self.role_chip.setText("SB")
            self.role_chip.setStyleSheet("border-radius: 10px; background-color: #1a4a90; border: 1.5px solid #85b7eb; color: #ffffff; font-size: 8px; font-weight: 500;")
            self.role_chip.move(-10, -10)
        elif role == "BB":
            self.role_chip.setText("BB")
            self.role_chip.setStyleSheet("border-radius: 10px; background-color: #7a5600; border: 1.5px solid #d4af37; color: #ffffff; font-size: 8px; font-weight: 500;")
            self.role_chip.move(-10, -10)

    def set_active(self, active: bool, is_allin: bool = False, is_folded: bool = False):
        if is_folded:
            self.setStyleSheet(self._base_style)
            return
        if is_allin:
            self.setStyleSheet("QFrame { background-color: rgba(15, 15, 32, 128); border: 1.5px solid #cc2222; border-radius: 6px; }")
        elif active:
            self.setStyleSheet("QFrame { background-color: rgba(15, 15, 32, 128); border: 1.5px solid #d4af37; border-radius: 6px; }")
        else:
            self.setStyleSheet(self._base_style)

    def show_timer(self, visible: bool):
        self.timer_bar.setVisible(visible)

    def update_cards(self, cards: list, hidden: bool = False):
        if hidden or not cards:
            self.card1.setText("")
            self.card1.setStyleSheet("background-color: #1a3a6e; border: 1px solid #2255aa; border-radius: 3px;")
            self.card2.setText("")
            self.card2.setStyleSheet("background-color: #1a3a6e; border: 1px solid #2255aa; border-radius: 3px;")
            return
        for idx, card in enumerate(cards[:2]):
            target = self.card1 if idx == 0 else self.card2
            if len(card) >= 2:
                suit = card[0]
                rank = card[1]
                rank_disp = '10' if rank == 'T' else rank
                sym = {'S': '♠', 'H': '♥', 'D': '♦', 'C': '♣'}.get(suit, suit)
                color = "#c0392b" if suit in ('H', 'D') else "#1a1a2e"
                target.setText(f"{rank_disp}\n{sym}")
                target.setStyleSheet(f"background-color: #ffffff; border: 0.5px solid #cccccc; border-radius: 3px; color: {color}; font-size: 10px; font-weight: 500; padding: 1px;")
            else:
                target.setText("")
                target.setStyleSheet("background-color: #1a3a6e; border: 1px solid #2255aa; border-radius: 3px;")

    def set_bet(self, amount: int):
        text = f"ставка: {amount}" if amount > 0 else ""
        self.role_bet_label.setText(text)

    def set_stack(self, amount: int):
        self.stack_label.setText(str(amount))


class ActionPanel(QFrame):
    """Панель действий под столом."""

    def __init__(self, on_action, parent=None):
        super().__init__(parent)
        self.on_action = on_action
        self.setFixedHeight(90)
        self.setStyleSheet("""
            QFrame {
                background-color: rgba(18, 18, 32, 128);
                border: 0.5px solid rgba(255, 255, 255, 21);
                border-radius: 8px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setSpacing(4)
        layout.setContentsMargins(20, 14, 20, 8)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(12)

        self.btn_fold = self._make_btn("Fold", "rgba(68, 68, 68, 128)", "#cccccc")
        self.btn_call = self._make_btn("Call", "rgba(26, 74, 144, 96)", "#85b7eb")
        self.btn_raise = self._make_btn("Raise ▲", "rgba(122, 86, 0, 96)", "#efb347")
        self.btn_allin = self._make_btn("All-in", "rgba(122, 21, 0, 96)", "#f87171")

        btn_row.addWidget(self.btn_fold)
        btn_row.addWidget(self.btn_call)
        btn_row.addWidget(self.btn_raise)
        btn_row.addWidget(self.btn_allin)
        layout.addLayout(btn_row)

        quick_row = QHBoxLayout()
        quick_row.setSpacing(10)
        self.quick_btns = []
        for label in ["½ банка", "¾ банка", "1x банк"]:
            btn = QPushButton(label)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 16);
                    border: 0.5px solid rgba(255, 255, 255, 32);
                    border-radius: 4px;
                    color: #aaaaaa;
                    font-size: 10px;
                    padding: 4px;
                    min-width: 120px;
                }
                QPushButton:hover { border-color: #d4af37; color: #d4af37; }
            """)
            self.quick_btns.append(btn)
            quick_row.addWidget(btn)
        layout.addLayout(quick_row)

        self.timer_bg = QLabel(self)
        self.timer_bg.setGeometry(20, 92, 606, 4)
        self.timer_bg.setStyleSheet("background-color: rgba(255, 255, 255, 21); border-radius: 2px;")
        self.timer_fg = QLabel(self)
        self.timer_fg.setGeometry(20, 92, 606, 4)
        self.timer_fg.setStyleSheet("background-color: #d4af37; border-radius: 2px;")

        self.btn_fold.clicked.connect(lambda: self._emit(0))
        self.btn_call.clicked.connect(lambda: self._emit(1))
        self.btn_raise.clicked.connect(lambda: self._emit(3))
        self.btn_allin.clicked.connect(lambda: self._emit(4))
        for i, btn in enumerate(self.quick_btns):
            btn.clicked.connect(lambda checked, idx=i: self._emit(2 if idx == 0 else 3 if idx == 1 else 3))

    def _make_btn(self, text, bg, fg):
        btn = QPushButton(text)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg};
                border: none;
                border-radius: 5px;
                color: {fg};
                font-size: 12px;
                font-weight: 500;
                padding: 8px;
                min-width: 130px;
                min-height: 36px;
            }}
            QPushButton:hover {{ background-color: {bg.replace('80', 'a0').replace('60', '80')}; }}
        """)
        return btn

    def _emit(self, action_id):
        self.on_action(action_id)

    def set_buttons_enabled(self, legal_actions):
        self.btn_fold.setEnabled(0 in legal_actions)
        self.btn_call.setEnabled(1 in legal_actions)
        self.btn_raise.setEnabled(2 in legal_actions or 3 in legal_actions)
        self.btn_allin.setEnabled(4 in legal_actions)
        for btn in self.quick_btns:
            btn.setEnabled(2 in legal_actions or 3 in legal_actions)

    def update_call_text(self, amount: int):
        text = f"Call {amount}" if amount > 0 else "Check"
        self.btn_call.setText(text)


class AdvisorPanel(QFrame):
    """Левая панель советника."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(170)
        self.setStyleSheet("""
            QFrame {
                background-color: rgba(18, 18, 32, 128);
                border: 0.5px solid rgba(255, 255, 255, 21);
                border-radius: 8px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setSpacing(8)
        layout.setContentsMargins(10, 14, 10, 10)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        title = QLabel("СОВЕТНИК")
        title.setStyleSheet("font-size: 10px; color: #888888; letter-spacing: 0.05em;")
        layout.addWidget(title)

        eq_layout = QHBoxLayout()
        self.eq_label = QLabel("Equity")
        self.eq_label.setStyleSheet("font-size: 10px; color: #888888;")
        self.eq_value = QLabel("0%")
        self.eq_value.setStyleSheet("font-size: 10px; font-weight: 500; color: #4ade80;")
        self.eq_value.setAlignment(Qt.AlignmentFlag.AlignRight)
        eq_layout.addWidget(self.eq_label)
        eq_layout.addWidget(self.eq_value)
        layout.addLayout(eq_layout)

        self.eq_bar_bg = QLabel()
        self.eq_bar_bg.setFixedHeight(6)
        self.eq_bar_bg.setStyleSheet("background-color: rgba(255, 255, 255, 21); border-radius: 3px;")
        self.eq_bar_fg = QLabel(self.eq_bar_bg)
        self.eq_bar_fg.setFixedHeight(6)
        self.eq_bar_fg.setStyleSheet("background-color: #4ade80; border-radius: 3px;")
        self.eq_bar_fg.setFixedWidth(0)
        layout.addWidget(self.eq_bar_bg)

        self.pot_odds_label = QLabel("Pot odds")
        self.pot_odds_label.setStyleSheet("font-size: 10px; color: #888888;")
        layout.addWidget(self.pot_odds_label)
        self.pot_odds_text = QLabel("Банк 0 / Колл 0")
        self.pot_odds_text.setStyleSheet("font-size: 11px; color: #dddddd;")
        layout.addWidget(self.pot_odds_text)
        self.pot_odds_ratio = QLabel("0 : 1  (0%)")
        self.pot_odds_ratio.setStyleSheet("font-size: 11px; color: #d4af37;")
        layout.addWidget(self.pot_odds_ratio)

        self.rec_box = QFrame()
        self.rec_box.setStyleSheet("""
            QFrame {
                background-color: rgba(74, 222, 128, 21);
                border: 0.5px solid rgba(74, 222, 128, 48);
                border-radius: 5px;
            }
        """)
        rec_layout = QVBoxLayout(self.rec_box)
        rec_layout.setSpacing(4)
        rec_layout.setContentsMargins(8, 6, 8, 6)
        self.rec_title = QLabel("Рекомендация")
        self.rec_title.setStyleSheet("font-size: 9px; color: rgba(74, 222, 128, 144);")
        rec_layout.addWidget(self.rec_title)
        self.rec_action = QLabel("")
        self.rec_action.setStyleSheet("font-size: 13px; font-weight: 500; color: #4ade80;")
        rec_layout.addWidget(self.rec_action)
        self.rec_reason = QLabel("")
        self.rec_reason.setStyleSheet("font-size: 10px; color: rgba(74, 222, 128, 112);")
        rec_layout.addWidget(self.rec_reason)
        layout.addWidget(self.rec_box)

        self.strength_label = QLabel("Сила руки")
        self.strength_label.setStyleSheet("font-size: 10px; color: #888888;")
        layout.addWidget(self.strength_label)

        dots_layout = QHBoxLayout()
        dots_layout.setSpacing(8)
        self.dots = []
        for _ in range(5):
            dot = QLabel("●")
            dot.setStyleSheet("font-size: 10px; color: rgba(255, 255, 255, 21);")
            dots_layout.addWidget(dot)
            self.dots.append(dot)
        layout.addLayout(dots_layout)

        self.strength_text = QLabel("")
        self.strength_text.setStyleSheet("font-size: 10px; color: #d4af37;")
        layout.addWidget(self.strength_text)

        sep = QLabel()
        sep.setFixedHeight(1)
        sep.setStyleSheet("background-color: rgba(255, 255, 255, 16);")
        layout.addWidget(sep)

        session_title = QLabel("СЕССИЯ")
        session_title.setStyleSheet("font-size: 10px; color: #888888;")
        layout.addWidget(session_title)

        self.stat_labels = {}
        for key in ["Рук", "Выиграно", "Прибыль", "VPIP"]:
            row = QHBoxLayout()
            k = QLabel(key)
            k.setStyleSheet("font-size: 11px; color: #888888;")
            v = QLabel("0")
            v.setStyleSheet("font-size: 11px; color: #dddddd;")
            v.setAlignment(Qt.AlignmentFlag.AlignRight)
            if key == "Прибыль":
                v.setStyleSheet("font-size: 11px; color: #4ade80;")
            row.addWidget(k)
            row.addWidget(v)
            self.stat_labels[key] = v
            layout.addLayout(row)

        layout.addStretch()

    def set_equity(self, value: float):
        pct = int(value * 100)
        self.eq_value.setText(f"{pct}%")
        self.eq_bar_fg.setFixedWidth(int(160 * value))
        if value > 0.5:
            color = "#4ade80"
        elif value > 0.3:
            color = "#eab308"
        else:
            color = "#ef4444"
        self.eq_bar_fg.setStyleSheet(f"background-color: {color}; border-radius: 3px;")
        self.eq_value.setStyleSheet(f"font-size: 10px; font-weight: 500; color: {color};")

    def set_pot_odds(self, pot: float, call: float):
        self.pot_odds_text.setText(f"Банк {int(pot)} / Колл {int(call)}")
        if call > 0:
            ratio = pot / call if call > 0 else 0
            equity_needed = call / (pot + call) if (pot + call) > 0 else 0
            self.pot_odds_ratio.setText(f"{ratio:.1f} : 1  ({int(equity_needed*100)}%)")
        else:
            self.pot_odds_ratio.setText("—")

    def set_recommendation(self, action: str, reason: str = ""):
        self.rec_action.setText(action)
        self.rec_reason.setText(reason)

    def set_strength(self, level: int, text: str):
        for i, dot in enumerate(self.dots):
            dot.setStyleSheet(f"font-size: 10px; color: {'#d4af37' if i < level else 'rgba(255, 255, 255, 21)'};")
        self.strength_text.setText(text)

    def set_stats(self, stats: dict):
        for key, val in stats.items():
            if key in self.stat_labels:
                self.stat_labels[key].setText(str(val))


class LogPanel(QFrame):
    """Правая панель лога."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(170)
        self.setStyleSheet("""
            QFrame {
                background-color: rgba(18, 18, 32, 128);
                border: 0.5px solid rgba(255, 255, 255, 21);
                border-radius: 8px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setSpacing(4)
        layout.setContentsMargins(10, 14, 10, 10)

        title = QLabel("ЛОГ")
        title.setStyleSheet("font-size: 10px; color: #888888; letter-spacing: 0.05em;")
        layout.addWidget(title)

        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.log_output.setStyleSheet("""
            QTextEdit {
                background-color: transparent;
                border: none;
                color: #888888;
                font-size: 11px;
            }
        """)
        layout.addWidget(self.log_output)

    def append(self, text: str, color: str = "#888888"):
        self.log_output.append(f'<span style="color:{color};">{text}</span>')

    def add_stage(self, text: str):
        self.log_output.append(f'<span style="color:#444455; font-size:9px;">── {text} ──</span>')

    def add_action(self, name: str, action: str, is_human: bool = False):
        color = "#85b7eb" if is_human else "#888888"
        self.log_output.append(f'<span style="color:{color};">{name}: {action}</span>')


class PokerTableWindow(QMainWindow):
    def __init__(self, engine: PokerEngine):
        super().__init__()
        self.engine = engine
        self.advisor = PokerAdvisor(num_simulations=200)
        self.setWindowTitle("ПокерИИ - Texas Hold'em")
        self.setStyleSheet("QMainWindow { background-color: #1a1a2e; }")

        self.current_stage = "Preflop"
        self.stage_names = {
            "Stage.PREFLOP": "Префлоп",
            "Stage.FLOP": "Флоп",
            "Stage.TURN": "Тёрн",
            "Stage.RIVER": "Ривер",
        }
        self.hand_count = 0

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setSpacing(8)
        self.main_layout.setContentsMargins(10, 10, 10, 10)

        self._init_top_bar()

        middle = QHBoxLayout()
        middle.setSpacing(10)

        self.advisor_panel = AdvisorPanel()
        middle.addWidget(self.advisor_panel)

        center = QVBoxLayout()
        center.setSpacing(6)

        self.table_widget = TableWidget()
        center.addWidget(self.table_widget, stretch=1)

        self.action_panel = ActionPanel(self.on_action_clicked)
        center.addWidget(self.action_panel)

        middle.addLayout(center, stretch=1)

        self.log_panel = LogPanel()
        middle.addWidget(self.log_panel)

        self.main_layout.addLayout(middle)

        icons = {1: "🦈", 2: "⛰️", 3: "🌀", 4: "🧮", 5: "🎓"}
        for i in range(6):
            icon = icons.get(i, "")
            name = f"{icon} Вы" if i == 0 else f"{icon} Игрок {i}"
            block = PlayerBlock(name, is_human=(i == 0), parent=self.table_widget)
            self.table_widget.player_blocks.append(block)

        self.player_card_widgets = []
        self.table_widget.player_cards_widget = QWidget(self.table_widget)
        pc_layout = QHBoxLayout(self.table_widget.player_cards_widget)
        pc_layout.setSpacing(8)
        pc_layout.setContentsMargins(0, 0, 0, 0)
        for _ in range(2):
            cw = CardWidget(size=CardWidget.SIZE_LARGE, parent=self.table_widget.player_cards_widget)
            pc_layout.addWidget(cw)
            self.player_card_widgets.append(cw)

        self.table_widget.player_combo_label = QLabel(self.table_widget)
        self.table_widget.player_combo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.table_widget.player_combo_label.setStyleSheet("font-size: 11px; color: #4ade80;")

        # Псевдонимы для совместимости методов
        self.player_blocks = self.table_widget.player_blocks
        self.player_cards_widget = self.table_widget.player_cards_widget
        self.player_combo_label = self.table_widget.player_combo_label

        self.start_new_game()

    def _init_top_bar(self):
        bar = QWidget()
        bar.setFixedHeight(36)
        bar.setStyleSheet("""
            QWidget {
                background-color: rgba(18, 18, 32, 128);
                border: 0.5px solid rgba(255, 255, 255, 21);
                border-radius: 8px;
            }
        """)
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(14, 0, 14, 0)

        self.title_label = QLabel("♠ Poker AI — Кэш 2/5")
        self.title_label.setStyleSheet("font-size: 13px; color: #a0a0b0;")
        layout.addWidget(self.title_label)

        layout.addStretch()

        self.hand_num_label = QLabel("Раздача #1")
        self.hand_num_label.setStyleSheet("font-size: 12px; color: #a0a0b0;")
        layout.addWidget(self.hand_num_label)

        layout.addStretch()

        self.session_profit = QLabel("+0")
        self.session_profit.setStyleSheet("font-size: 12px; color: #4ade80;")
        layout.addWidget(self.session_profit)

        self.main_layout.addWidget(bar)

    def start_new_game(self):
        try:
            self.hand_count += 1
            state, player_id = self.engine.reset()
            self.log_panel.add_stage(f"Раздача #{self.hand_count}")
            self.current_stage = "Preflop"
            self.update_ui(state, player_id)
            if player_id != 0:
                QTimer.singleShot(1000, self.ai_turn)
        except Exception as e:
            print(f"ERROR in start_new_game: {e}")
            import traceback
            traceback.print_exc()

    def update_ui(self, state, current_player_id):
        raw_obs = state['raw_obs']
        perfect_info = self.engine.get_perfect_information()
        all_hands = perfect_info['hand_cards']
        public_cards = perfect_info['public_card'] if perfect_info['public_card'] is not None else []

        dealer_id = perfect_info['dealer_id']
        sb_id = (dealer_id + 1) % 6
        bb_id = (dealer_id + 2) % 6

        stage_key = str(self.engine.env.game.stage)
        stage_name = self.stage_names.get(stage_key, stage_key)
        if stage_name != self.current_stage:
            self.current_stage = stage_name
            cards_str = " ".join(public_cards) if public_cards else ""
            self.log_panel.add_stage(f"{stage_name}: {cards_str}" if cards_str else stage_name)

        layout = self.table_widget.community_cards_widget.layout()
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        for card in public_cards:
            layout.addWidget(CardWidget(card))
        for _ in range(5 - len(public_cards)):
            layout.addWidget(CardWidget(hidden=True))

        self.table_widget.pot_label.setText(f"Банк: {raw_obs['pot']}")
        self.hand_num_label.setText(f"Раздача #{self.hand_count}")

        for i in range(6):
            block = self.player_blocks[i]

            role = ""
            if i == dealer_id:
                role = "D"
            elif i == sb_id:
                role = "SB"
            elif i == bb_id:
                role = "BB"
            block.set_role(role)

            if i < len(raw_obs['stakes']):
                block.set_stack(raw_obs['stakes'][i])

            if 'all_chips' in raw_obs and i < len(raw_obs['all_chips']):
                block.set_bet(raw_obs['all_chips'][i])

            player_hand = all_hands[i] if i < len(all_hands) else []
            is_folded = not player_hand

            block.set_active(i == current_player_id, is_allin=False, is_folded=is_folded)
            block.show_timer(i == current_player_id and not self.engine.is_game_over)

            if i == 0:
                for idx, cw in enumerate(self.player_card_widgets):
                    if idx < len(player_hand):
                        cw.set_card(player_hand[idx])
                    else:
                        cw.setText("")
                        cw.setStyleSheet("background: transparent;")
                if player_hand:
                    category, _ = evaluate_hand(player_hand + public_cards)
                    self.player_combo_label.setText(get_hand_name(category))
                else:
                    self.player_combo_label.setText("Сброс")
                block.update_cards([], hidden=True)
            else:
                block.update_cards(player_hand, hidden=(not self.engine.is_game_over))

        if current_player_id == 0 and not self.engine.is_game_over:
            equity = self.advisor.calculate_equity(all_hands[0], public_cards, 5)
            call_amount = max(raw_obs['all_chips']) - raw_obs['my_chips']
            pot = float(raw_obs['pot'])
            self.advisor_panel.set_equity(equity)
            self.advisor_panel.set_pot_odds(pot, float(call_amount))

            advice_text = self.advisor.get_advice(equity, pot, float(call_amount), 0, dealer_id, all_hands[0])
            self.advisor_panel.set_recommendation(advice_text.split("\n")[0], "")

            if public_cards:
                cat, _ = evaluate_hand(all_hands[0] + public_cards)
            else:
                cat, _ = evaluate_hand(all_hands[0])
            strength_map = {0: 0, 1: 1, 2: 2, 3: 3, 4: 3, 5: 4, 6: 4, 7: 5, 8: 5, 9: 5}
            level = strength_map.get(cat, 2)
            self.advisor_panel.set_strength(level, get_hand_name(cat))

        is_human_turn = (current_player_id == 0 and not self.engine.is_game_over)
        self.action_panel.set_buttons_enabled(self.engine.legal_actions)
        if is_human_turn:
            call_amount = max(raw_obs['all_chips']) - raw_obs['my_chips']
            self.action_panel.update_call_text(call_amount)

    def on_action_clicked(self, action_id):
        action_name = self.engine.env.actions(action_id).name
        self.log_panel.add_action("Ты", action_name, is_human=True)
        state, next_player = self.engine.step(action_id)
        self.update_ui(state, next_player)
        if self.engine.is_game_over:
            self.handle_game_over()
        elif next_player != 0:
            QTimer.singleShot(1000, self.ai_turn)

    def ai_turn(self):
        if self.engine.is_game_over:
            return
        current_player = self.engine.current_player_id
        agent = self.engine.agents[current_player]
        base_delay = 1000
        if hasattr(agent, 'aggression_factor'):
            if agent.aggression_factor > 1.2:
                base_delay = 800
            elif agent.aggression_factor < 0.8:
                base_delay = 2000
        action = agent.step(self.engine.current_state)
        action_name = self.engine.env.actions(action).name
        name = agent.name if hasattr(agent, 'name') else f"Игрок {current_player}"
        self.log_panel.add_action(name, action_name)
        state, next_player = self.engine.step(action)
        self.update_ui(state, next_player)
        if self.engine.is_game_over:
            self.handle_game_over()
        elif next_player != 0:
            QTimer.singleShot(base_delay, self.ai_turn)

    def handle_game_over(self):
        payoffs = self.engine.get_payoffs()
        self.log_panel.add_stage("ИГРА ОКОНЧЕНА")
        perfect_info = self.engine.get_perfect_information()
        all_hands = perfect_info['hand_cards']
        for i, p in enumerate(payoffs):
            agent = self.engine.agents[i] if i < len(self.engine.agents) else None
            name = agent.name if hasattr(agent, 'name') else ("Ты" if i == 0 else f"Игрок {i}")
            hand_str = f" [{','.join(all_hands[i])}]" if i < len(all_hands) else ""
            result = "Выиграл" if p > 0 else "Проиграл"
            color = "#4ade80" if p > 0 else "#ef4444"
            self.log_panel.append(f"{name}{hand_str}: {result} {abs(p)}", color)
        state = self.engine.current_state
        self.update_ui(state, -1)
        QTimer.singleShot(4000, self.restart)

    def restart(self):
        """Запускает следующую раздачу."""
        self.start_new_game()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_F11:
            if self.isFullScreen():
                self.showNormal()
            else:
                self.showFullScreen()






