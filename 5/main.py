import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget,
                               QLabel, QVBoxLayout)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QPoint
from PySide6.QtGui import QPixmap, QKeyEvent, QPainter
from PySide6.QtUiTools import QUiLoader

class UFOGame(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Управление НЛО")
        self.setGeometry(100, 100, 800, 600)
        self.setup_ui()
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #1a237e, stop:1 #283593);
        """)
        layout = QVBoxLayout(central_widget)
        title_label = QLabel("🚀 Управление НЛО")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            font-size: 18pt; 
            font-weight: bold; 
            color: white;
            padding: 10px;
        """)
        layout.addWidget(title_label)
        instruction_label = QLabel("Используйте стрелки на клавиатуре для управления НЛО")
        instruction_label.setAlignment(Qt.AlignCenter)
        instruction_label.setStyleSheet("color: white; font-size: 12pt;")
        layout.addWidget(instruction_label)
        self.game_area = QWidget()
        self.game_area.setMinimumSize(600, 400)
        self.game_area.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0d47a1, stop:1 #1565c0);
                border: 2px solid #ffffff;
                border-radius: 10px;
            }
        """)
        layout.addWidget(self.game_area)
        controls_label = QLabel("↑ - Вверх | ↓ - Вниз | ← - Влево | → - Вправо")
        controls_label.setAlignment(Qt.AlignCenter)
        controls_label.setStyleSheet("color: white; font-size: 11pt; padding: 5px;")
        layout.addWidget(controls_label)
        self.position_label = QLabel("Позиция: X=300, Y=200")
        self.position_label.setAlignment(Qt.AlignCenter)
        self.position_label.setStyleSheet("""
            color: white; 
            font-size: 11pt; 
            background-color: rgba(0,0,0,0.3);
            padding: 5px;
            border-radius: 5px;
        """)
        layout.addWidget(self.position_label)
        self.setup_game()

    def setup_game(self):
        self.setFocusPolicy(Qt.StrongFocus)
        self.game_area.setFocusPolicy(Qt.StrongFocus)
        self.ufo_size = 80
        self.move_step = 20
        self.ufo_x = (self.game_area.width() - self.ufo_size) // 2
        self.ufo_y = (self.game_area.height() - self.ufo_size) // 2
        self.ufo_label = QLabel(self.game_area)
        self.ufo_label.setFixedSize(self.ufo_size, self.ufo_size)
        self.create_ufo_image()
        self.ufo_label.move(self.ufo_x, self.ufo_y)
        self.animation = QPropertyAnimation(self.ufo_label, b"pos")
        self.animation.setDuration(200)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        self.update_position_display()

    def create_ufo_image(self):
        from PySide6.QtCore import QSize
        pixmap = QPixmap(QSize(self.ufo_size, self.ufo_size))
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setBrush(Qt.gray)
        painter.setPen(Qt.darkGray)
        painter.drawEllipse(10, 35, 60, 20)
        painter.setBrush(Qt.lightGray)
        painter.drawEllipse(15, 20, 50, 30)
        painter.setBrush(Qt.cyan)
        painter.setPen(Qt.darkCyan)
        painter.drawEllipse(25, 10, 30, 25)
        painter.setBrush(Qt.red)
        painter.drawEllipse(20, 50, 8, 4)
        painter.setBrush(Qt.green)
        painter.drawEllipse(35, 50, 8, 4)
        painter.setBrush(Qt.blue)
        painter.drawEllipse(50, 50, 8, 4)
        painter.setBrush(Qt.yellow)
        painter.drawEllipse(35, 52, 10, 6)
        painter.end()
        self.ufo_label.setPixmap(pixmap)
        self.ufo_label.setStyleSheet("background: transparent;")

    def keyPressEvent(self, event: QKeyEvent):
        area_width = self.game_area.width()
        area_height = self.game_area.height()
        new_x, new_y = self.ufo_x, self.ufo_y
        if event.key() == Qt.Key_Left:
            new_x -= self.move_step
        elif event.key() == Qt.Key_Right:
            new_x += self.move_step
        elif event.key() == Qt.Key_Up:
            new_y -= self.move_step
        elif event.key() == Qt.Key_Down:
            new_y += self.move_step
        else:
            return
        if new_x < -self.ufo_size:
            new_x = area_width
        elif new_x > area_width:
            new_x = -self.ufo_size
        if new_y < -self.ufo_size:
            new_y = area_height
        elif new_y > area_height:
            new_y = -self.ufo_size
        self.ufo_x = new_x
        self.ufo_y = new_y
        self.animate_move()
        self.update_position_display()

    def animate_move(self):
        self.animation.stop()
        self.animation.setStartValue(self.ufo_label.pos())
        self.animation.setEndValue(QPoint(self.ufo_x, self.ufo_y))
        self.animation.start()

    def update_position_display(self):
        display_x = self.ufo_x + self.ufo_size // 2
        display_y = self.ufo_y + self.ufo_size // 2
        self.position_label.setText(f"Позиция: X={display_x}, Y={display_y}")

def main():
    app = QApplication(sys.argv)
    window = UFOGame()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()