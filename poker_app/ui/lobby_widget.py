# README: Главное меню (лобби) приложения ПокерИИ.

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QLineEdit, QStackedWidget)
from PyQt6.QtCore import Qt
from poker_app.ui.table_widget import PokerTableWindow

class LobbyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ПокерИИ — Texas Hold'em")
        self.setStyleSheet("QMainWindow { background-color: #1a1a2e; }")

        # Центральный виджет
        cw = QWidget()
        self.setCentralWidget(cw)
        ml = QVBoxLayout(cw)
        ml.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ml.setSpacing(20)
        ml.setContentsMargins(40, 40, 40, 40)

        # Заголовок
        title = QLabel("♠  POKER AI  ♣")
        title.setStyleSheet("font-size: 42px; color: #d4af37; font-weight: 500;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ml.addWidget(title)

        subtitle = QLabel("Texas No-Limit Hold'em")
        subtitle.setStyleSheet("font-size: 14px; color: #555566;")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ml.addWidget(subtitle)

        # Поле имени игрока
        name_input = QLineEdit()
        name_input.setPlaceholderText("Имя игрока...")
        name_input.setStyleSheet("""
            background-color: rgba(15, 15, 32, 128);
            border: 1px solid rgba(255, 255, 255, 32);
            border-radius: 6px;
            color: #555566;
            font-size: 13px;
            padding: 8px;
            max-width: 300px;
        """)
        name_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ml.addWidget(name_input, alignment=Qt.AlignmentFlag.AlignCenter)

        # Кнопки режимов
        modes_layout = QHBoxLayout()
        modes_layout.setSpacing(20)

        self.btn_cash = QPushButton("Кэш-игра\nДокупка в любой момент")
        self.btn_cash.setStyleSheet("""
            QPushButton {
                background-color: rgba(15, 15, 32, 128);
                border: 1px solid rgba(212, 175, 55, 80);
                border-radius: 10px;
                color: #d4af37;
                font-size: 15px;
                font-weight: 500;
                padding: 15px;
                min-width: 240px;
                min-height: 80px;
            }
            QPushButton:hover { background-color: #1a1a3e; border-color: #d4af37; }
        """)
        self.btn_cash.setCheckable(True)
        self.btn_cash.setChecked(True)

        self.btn_tournament = QPushButton("Турнир\nФикс. стек, выбывание")
        self.btn_tournament.setStyleSheet("""
            QPushButton {
                background-color: rgba(15, 15, 32, 128);
                border: 1px solid rgba(255, 255, 255, 32);
                border-radius: 10px;
                color: #dddddd;
                font-size: 15px;
                font-weight: 500;
                padding: 15px;
                min-width: 240px;
                min-height: 80px;
            }
            QPushButton:hover { background-color: #1a1a3e; border-color: #888888; }
            QPushButton:checked {
                border-color: rgba(212, 175, 55, 80);
                color: #d4af37;
            }
        """)
        self.btn_tournament.setCheckable(True)

        self.btn_cash.clicked.connect(lambda: self.select_mode("cash"))
        self.btn_tournament.clicked.connect(lambda: self.select_mode("tournament"))

        modes_layout.addWidget(self.btn_cash)
        modes_layout.addWidget(self.btn_tournament)
        ml.addLayout(modes_layout)

        # Уровни блайндов
        blinds_label = QLabel("Выбери уровень блайндов")
        blinds_label.setStyleSheet("font-size: 11px; color: #888888;")
        blinds_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ml.addWidget(blinds_label)

        blinds_layout = QHBoxLayout()
        blinds_layout.setSpacing(12)

        self.blind_levels = ["1 / 2", "2 / 5", "5 / 10", "25 / 50"]
        self.blind_buttons = []
        for i, level in enumerate(self.blind_levels):
            btn = QPushButton(level)
            active = i == 0
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: rgba(15, 15, 32, 128);
                    border: 1px solid {'#d4af37' if active else 'rgba(255, 255, 255, 21)'};
                    border-radius: 6px;
                    color: {'#d4af37' if active else '#888888'};
                    font-size: 13px;
                    padding: 8px;
                    min-width: 120px;
                }}
                QPushButton:hover {{ border-color: #d4af37; }}
            """)
            btn.setCheckable(True)
            btn.setChecked(active)
            btn.clicked.connect(lambda checked, b=btn, idx=i: self.select_blind(b, idx))
            self.blind_buttons.append(btn)
            blinds_layout.addWidget(btn)
        ml.addLayout(blinds_layout)

        # Buy-in и сложность
        settings_layout = QHBoxLayout()
        settings_layout.setSpacing(40)

        buyin_widget = QWidget()
        buyin_layout = QVBoxLayout(buyin_widget)
        buyin_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        buyin_label = QLabel("Buy-in")
        buyin_label.setStyleSheet("font-size: 11px; color: #888888;")
        buyin_layout.addWidget(buyin_label)
        buyin_value = QLabel("200 фишек")
        buyin_value.setStyleSheet("font-size: 13px; color: #dddddd;")
        buyin_layout.addWidget(buyin_value)
        settings_layout.addWidget(buyin_widget)

        diff_widget = QWidget()
        diff_layout = QVBoxLayout(diff_widget)
        diff_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        diff_label = QLabel("Сложность ИИ")
        diff_label.setStyleSheet("font-size: 11px; color: #888888;")
        diff_layout.addWidget(diff_label)

        diff_options = QHBoxLayout()
        self.diff_buttons = []
        difficulties = [("Новичок", "#d4af37"), ("Средний", "rgba(255, 255, 255, 21)"), ("Эксперт", "rgba(255, 255, 255, 21)")]
        for name, color in difficulties:
            btn = QPushButton(name)
            btn.setStyleSheet(f"""
                background-color: transparent;
                border: none;
                color: {color};
                font-size: 11px;
                padding: 4px 8px;
            """)
            diff_options.addWidget(btn)
            self.diff_buttons.append(btn)
        diff_layout.addLayout(diff_options)
        settings_layout.addWidget(diff_widget)

        ml.addLayout(settings_layout)

        # Кнопка старта
        self.btn_start = QPushButton("НАЧАТЬ ИГРУ")
        self.btn_start.setStyleSheet("""
            QPushButton {
                background-color: #1e4d1a;
                border: 1px solid rgba(74, 222, 128, 64);
                border-radius: 8px;
                color: #4ade80;
                font-size: 16px;
                font-weight: 500;
                padding: 12px;
                max-width: 300px;
                min-height: 50px;
            }
            QPushButton:hover { background-color: #2a6b24; border-color: #4ade80; }
        """)
        self.btn_start.clicked.connect(self.start_game)
        ml.addWidget(self.btn_start, alignment=Qt.AlignmentFlag.AlignCenter)

        self.selected_mode = "cash"
        self.selected_blind = "1 / 2"

    def select_mode(self, mode):
        self.selected_mode = mode
        if mode == "cash":
            self.btn_cash.setChecked(True)
            self.btn_tournament.setChecked(False)
        else:
            self.btn_cash.setChecked(False)
            self.btn_tournament.setChecked(True)

    def select_blind(self, btn, idx):
        for b in self.blind_buttons:
            b.setChecked(False)
            b.setStyleSheet("""
                QPushButton {
                    background-color: rgba(15, 15, 32, 128);
                    border: 1px solid rgba(255, 255, 255, 21);
                    border-radius: 6px;
                    color: #888888;
                    font-size: 13px;
                    padding: 8px;
                    min-width: 120px;
                }
                QPushButton:hover { border-color: #d4af37; }
            """)
        btn.setChecked(True)
        btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(15, 15, 32, 128);
                border: 1px solid #d4af37;
                border-radius: 6px;
                color: #d4af37;
                font-size: 13px;
                padding: 8px;
                min-width: 120px;
            }
            QPushButton:hover { border-color: #d4af37; }
        """)
        self.selected_blind = self.blind_levels[idx]

    def start_game(self):
        from poker_app.game.engine import PokerEngine
        from poker_app.agents.dqn_agent import DQNPokerAgent
        from poker_app.agents.cfr_agent import CFRPokerAgent
        from poker_app.agents.nfsp_agent import NFSPPokerAgent
        from rlcard.agents import RandomAgent

        engine = PokerEngine(num_players=6)
        agents = [RandomAgent(num_actions=engine.env.num_actions)]
        for i in range(1, 6):
            if i == 2: agents.append(CFRPokerAgent(i, engine.env))
            elif i == 3: agents.append(NFSPPokerAgent(i, engine.env.num_actions, engine.env.state_shape[0]))
            else: agents.append(DQNPokerAgent(i, engine.env.num_actions, engine.env.state_shape[0]))
        engine.set_agents(agents)

        self.game_window = PokerTableWindow(engine)
        self.game_window.showMaximized()
        self.close()
