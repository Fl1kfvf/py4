import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QDialog, QMessageBox,QTableWidgetItem, QFileDialog)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from database import Database
from ui_login import Ui_LoginWindow
from ui_main_window import Ui_MainWindow
from ui_book_dialog import Ui_BookDialog
from ui_book_view_dialog import Ui_BookViewDialog


class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_LoginWindow()
        self.ui.setupUi(self)
        self.db = Database()

        self.ui.login_button.clicked.connect(self.login)
        self.ui.register_button.clicked.connect(self.register)
        self.ui.password_input.returnPressed.connect(self.login)

        self.main_window = None

    def login(self):
        username = self.ui.username_input.text()
        password = self.ui.password_input.text()

        if not username or not password:
            self.show_message("Введите логин и пароль")
            return

        if self.db.verify_user(username, password):
            self.hide()
            self.main_window = MainWindow(self.db, username)
            self.main_window.show()
        else:
            self.show_message("Неверный логин или пароль")

    def register(self):
        username = self.ui.username_input.text()
        password = self.ui.password_input.text()

        if not username or not password:
            self.show_message("Введите логин и пароль")
            return

        if self.db.user_exists(username):
            self.show_message("Пользователь с таким логином уже существует")
            return

        if self.db.add_user(username, password):
            self.show_message("Регистрация успешна! Теперь войдите в систему", is_error=False)
            self.ui.username_input.clear()
            self.ui.password_input.clear()
        else:
            self.show_message("Ошибка при регистрации")

    def show_message(self, message, is_error=True):
        self.ui.message_label.setText(message)
        if not is_error:
            self.ui.message_label.setStyleSheet("color: green;")
        else:
            self.ui.message_label.setStyleSheet("color: red;")


class BookDialog(QDialog):
    def __init__(self, db, book_id=None):
        super().__init__()
        self.ui = Ui_BookDialog()
        self.ui.setupUi(self)
        self.db = db
        self.book_id = book_id
        self.image_path = None

        self.default_pixmap = QPixmap(200, 250)
        self.default_pixmap.fill(Qt.lightGray)

        self.ui.image_label.setPixmap(self.default_pixmap)

        self.ui.browse_button.clicked.connect(self.browse_image)
        self.ui.save_button.clicked.connect(self.save_book)
        self.ui.cancel_button.clicked.connect(self.reject)

        if book_id:
            self.load_book_data()

    def browse_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Выберите изображение", "",
            "Images (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        if file_path:
            self.image_path = file_path
            self.ui.image_path_label.setText(os.path.basename(file_path))

            pixmap = QPixmap(file_path)
            scaled_pixmap = pixmap.scaled(200, 250, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.ui.image_label.setPixmap(scaled_pixmap)

    def load_book_data(self):
        book = self.db.get_book_by_id(self.book_id)
        if book:
            self.ui.title_input.setText(book[1])
            self.ui.author_input.setText(book[2])
            self.ui.year_input.setValue(book[3])
            self.ui.genre_input.setText(book[4])

            if book[5]:  # image_path
                self.image_path = book[5]
                self.ui.image_path_label.setText(os.path.basename(book[5]))
                if os.path.exists(book[5]):
                    pixmap = QPixmap(book[5])
                    scaled_pixmap = pixmap.scaled(200, 250, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                    self.ui.image_label.setPixmap(scaled_pixmap)

    def save_book(self):
        title = self.ui.title_input.text()
        author = self.ui.author_input.text()
        year = self.ui.year_input.value()
        genre = self.ui.genre_input.text()

        if not title or not author or not genre:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля")
            return

        if self.book_id:
            self.db.update_book(self.book_id, title, author, year, genre, self.image_path)
        else:
            self.db.add_book(title, author, year, genre, self.image_path)
        self.accept()

class BookViewDialog(QDialog):
    def __init__(self, db, book_id):
        super().__init__()
        self.ui = Ui_BookViewDialog()
        self.ui.setupUi(self)
        self.db = db

        self.default_pixmap = QPixmap(200, 250)
        self.default_pixmap.fill(Qt.lightGray)
        self.ui.image_label.setPixmap(self.default_pixmap)
        self.ui.close_button.clicked.connect(self.accept)
        self.load_book_data(book_id)

    def load_book_data(self, book_id):
        book = self.db.get_book_by_id(book_id)
        if book:
            self.ui.title_label.setText(f"Название: {book[1]}")
            self.ui.author_label.setText(f"Автор: {book[2]}")
            self.ui.year_label.setText(f"Год издания: {book[3]}")
            self.ui.genre_label.setText(f"Жанр: {book[4]}")

            if book[5] and os.path.exists(book[5]):  # image_path
                pixmap = QPixmap(book[5])
                scaled_pixmap = pixmap.scaled(200, 250, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.ui.image_label.setPixmap(scaled_pixmap)

class MainWindow(QMainWindow):
    def __init__(self, db, username):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.db = db
        self.username = username

        self.setWindowTitle(f"Каталог библиотеки - Пользователь: {username}")

        self.ui.books_table.setColumnWidth(0, 50)  # ID
        self.ui.books_table.setColumnWidth(1, 200)  # Название
        self.ui.books_table.setColumnWidth(2, 150)  # Автор
        self.ui.books_table.setColumnWidth(3, 80)  # Год
        self.ui.books_table.setColumnWidth(4, 120)  # Жанр

        self.ui.search_button.clicked.connect(self.search_books)
        self.ui.show_all_button.clicked.connect(self.load_books)
        self.ui.add_button.clicked.connect(self.add_book)
        self.ui.edit_button.clicked.connect(self.edit_book)
        self.ui.delete_button.clicked.connect(self.delete_book)
        self.ui.view_button.clicked.connect(self.view_book)
        self.ui.search_input.returnPressed.connect(self.search_books)

        self.load_books()

    def load_books(self):
        books = self.db.get_all_books()
        self.display_books(books)

    def search_books(self):
        search_text = self.ui.search_input.text()
        search_type = self.ui.search_type.currentText()

        if not search_text:
            self.load_books()
            return

        if search_type == "По автору":
            books = self.db.search_books_by_author(search_text)
        else:
            books = self.db.search_books_by_title(search_text)

        self.display_books(books)

    def display_books(self, books):
        self.ui.books_table.setRowCount(len(books))

        for row, book in enumerate(books):
            for col, value in enumerate(book[:5]):  # Показываем только первые 5 полей
                item = QTableWidgetItem(str(value))
                self.ui.books_table.setItem(row, col, item)

    def get_selected_book_id(self):
        selected_items = self.ui.books_table.selectedItems()
        if not selected_items:
            return None

        return int(self.ui.books_table.item(selected_items[0].row(), 0).text())

    def add_book(self):
        dialog = BookDialog(self.db)
        if dialog.exec() == QDialog.Accepted:
            self.load_books()

    def edit_book(self):
        book_id = self.get_selected_book_id()
        if not book_id:
            QMessageBox.warning(self, "Ошибка", "Выберите книгу для редактирования")
            return

        dialog = BookDialog(self.db, book_id)
        if dialog.exec() == QDialog.Accepted:
            self.load_books()

    def delete_book(self):
        book_id = self.get_selected_book_id()
        if not book_id:
            QMessageBox.warning(self, "Ошибка", "Выберите книгу для удаления")
            return

        reply = QMessageBox.question(
            self, "Подтверждение",
            "Вы уверены, что хотите удалить эту книгу?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.db.delete_book(book_id)
            self.load_books()

    def view_book(self):
        book_id = self.get_selected_book_id()
        if not book_id:
            QMessageBox.warning(self, "Ошибка", "Выберите книгу для просмотра")
            return

        dialog = BookViewDialog(self.db, book_id)
        dialog.exec()

def main():
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()
    sys.exit(app.exec())
if __name__ == "__main__":
    main()