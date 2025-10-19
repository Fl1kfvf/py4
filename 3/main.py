import sys
import random
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt, QPoint
from PySide6.QtGui import QPainter, QColor, QPolygon
from PySide6.QtUiTools import QUiLoader
import os

class DrawingWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.shapes = []
        self.setMinimumSize(600, 400)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(self.backgroundRole(), Qt.white)
        self.setPalette(palette)
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.add_shape('circle', event.position().toPoint())
        elif event.button() == Qt.RightButton:
            self.add_shape('square', event.position().toPoint())
        self.update()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Space:
            cursor_pos = self.mapFromGlobal(QApplication.primaryScreen().cursor().pos())
            self.add_shape('triangle', cursor_pos)
            self.update()

    def add_shape(self, shape_type, position):
        size = random.randint(20, 80)
        color = QColor(
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
        self.shapes.append({
            'type': shape_type,
            'position': position,
            'size': size,
            'color': color
        })

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        for shape in self.shapes:
            painter.setBrush(shape['color'])
            painter.setPen(shape['color'])
            x = shape['position'].x() - shape['size'] // 2
            y = shape['position'].y() - shape['size'] // 2
            if shape['type'] == 'circle':
                painter.drawEllipse(x, y, shape['size'], shape['size'])

            elif shape['type'] == 'square':
                painter.drawRect(x, y, shape['size'], shape['size'])

            elif shape['type'] == 'triangle':
                half_size = shape['size'] // 2
                triangle = QPolygon([
                    QPoint(x + half_size, y),
                    QPoint(x, y + shape['size']),
                    QPoint(x + shape['size'], y + shape['size'])
                ])
                painter.drawPolygon(triangle)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.drawing_widget = DrawingWidget()
        layout = self.centralwidget.layout()
        if layout:
            old_widget = self.centralwidget.findChild(QWidget, "drawingWidget")
            if old_widget:
                layout.replaceWidget(old_widget, self.drawing_widget)
                old_widget.deleteLater()
        self.setWindowTitle("Рисовалка фигур")

    def load_ui(self):
        try:
            ui_file = "drawing_app.ui"
            if not os.path.exists(ui_file):
                self.create_basic_ui()
                return
            loader = QUiLoader()
            file = open(ui_file, "r", encoding="utf-8")
            self.ui = loader.load(file, self)
            file.close()
            self.centralwidget = self.ui.findChild(QWidget, "centralwidget")
            self.setCentralWidget(self.centralwidget)

        except Exception as e:
            print(f"Ошибка загрузки UI: {e}")
            self.create_basic_ui()
    def create_basic_ui(self):
        self.centralwidget = QWidget()
        self.setCentralWidget(self.centralwidget)
        layout = QVBoxLayout(self.centralwidget)

        instruction_label = QLabel()
        instruction_label.setText(
            "<html><head/><body>"
            "<p align='center'><span style='font-size:12pt; font-weight:600;'>Управление:</span></p>"
            "<p align='center'>Левая кнопка мыши - Круг</p>"
            "<p align='center'>Правая кнопка мыши - Квадрат</p>"
            "<p align='center'>Пробел - Треугольник</p>"
            "</body></html>"
        )
        layout.addWidget(instruction_label)
        self.drawing_widget = DrawingWidget()
        layout.addWidget(self.drawing_widget)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()