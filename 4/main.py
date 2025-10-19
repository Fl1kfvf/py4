import sys
import random
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt, QTimer

class SimpleRunawayButton(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Убегающая кнопка")
        self.setGeometry(100, 100, 800, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        title_label = QLabel("Убегающая кнопка")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 16pt; font-weight: bold;")
        layout.addWidget(title_label)
        instruction_label = QLabel("Попробуйте навести курсор на кнопку!")
        instruction_label.setAlignment(Qt.AlignCenter)
        instruction_label.setStyleSheet("font-size: 14px; color: #666; padding: 10px;")
        layout.addWidget(instruction_label)

        self.button_area = QWidget()
        self.button_area.setMinimumSize(600, 400)
        self.button_area.setStyleSheet("background-color: white; border: 2px dashed #ccc; border-radius: 10px;")
        layout.addWidget(self.button_area)
        self.button = QPushButton("Поймай меня <3", self.button_area)
        self.button.setFixedSize(120, 50)
        self.button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)

        self.center_button()
        self.button.enterEvent = self.on_button_enter
        self.stats_label = QLabel("Попытки: 0")
        self.stats_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.stats_label)
        self.attempts = 0

    def center_button(self):
        area_rect = self.button_area.rect()
        button_rect = self.button.rect()
        x = (area_rect.width() - button_rect.width()) // 2
        y = (area_rect.height() - button_rect.height()) // 2
        self.button.move(x, y)

    def on_button_enter(self, event):
        area_width = self.button_area.width()
        area_height = self.button_area.height()
        button_width = self.button.width()
        button_height = self.button.height()

        new_x = random.randint(0, area_width - button_width)
        new_y = random.randint(0, area_height - button_height)

        self.button.move(new_x, new_y)
        self.attempts += 1
        self.stats_label.setText(f"Попытки: {self.attempts}")
        from PySide6.QtGui import QEnterEvent
        super(type(self.button), self.button).enterEvent(event)

def main():
    app = QApplication(sys.argv)
    window = SimpleRunawayButton()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()