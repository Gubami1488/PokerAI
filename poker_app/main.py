# README: Главный файл для запуска приложения с графическим интерфейсом (PyQt6).

import sys
import os
import traceback

# Добавляем корень проекта в пути поиска модулей
current_file_path = os.path.abspath(__file__)
project_root = os.path.dirname(os.path.dirname(current_file_path))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

def main():
    try:
        from PyQt6.QtWidgets import QApplication
        from poker_app.ui.lobby_widget import LobbyWindow

        app = QApplication(sys.argv)

        window = LobbyWindow()
        window.showMaximized()

        sys.exit(app.exec())
    except Exception:
        print("\n!!! ПРОИЗОШЛА ОШИБКА ПРИ ЗАПУСКЕ !!!\n")
        traceback.print_exc()
        input("\nНажмите Enter, чтобы закрыть...")

if __name__ == "__main__":
    main()
