import sys
import sqlite3
from datetime import datetime
from PySide6.QtWidgets import (QApplication, QMainWindow, QDialog, QMessageBox, QTableWidgetItem, QHeaderView)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from ui_main_window import Ui_MainWindow
from ui_film_dialog import Ui_FilmDialog

class Database:
    def __init__(self):
        self.conn = sqlite3.connect('films_db.sqlite')
        self.conn.row_factory = sqlite3.Row  # Для доступа к колонкам по имени
        self.cursor = self.conn.cursor()

    def get_all_films(self):
        self.cursor.execute('''
            SELECT f.id, f.title, f.director, f.release_year, f.duration, 
                   g.name as genre_name, f.description
            FROM films f
            LEFT JOIN genres g ON f.genre_id = g.id
            ORDER BY f.title
        ''')
        return self.cursor.fetchall()

    def search_films(self, search_text):
        self.cursor.execute('''
            SELECT f.id, f.title, f.director, f.release_year, f.duration, 
                   g.name as genre_name, f.description
            FROM films f
            LEFT JOIN genres g ON f.genre_id = g.id
            WHERE f.title LIKE ?
            ORDER BY f.title
        ''', (f'%{search_text}%',))
        return self.cursor.fetchall()

    def get_all_genres(self):
        self.cursor.execute('SELECT id, name FROM genres ORDER BY name')
        return self.cursor.fetchall()

    def get_genre_id_by_name(self, genre_name):
        self.cursor.execute('SELECT id FROM genres WHERE name = ?', (genre_name,))
        result = self.cursor.fetchone()
        return result['id'] if result else None

    def add_film(self, title, director, release_year, duration, genre_name, description):
        genre_id = self.get_genre_id_by_name(genre_name)

        self.cursor.execute('''
            INSERT INTO films (title, director, release_year, duration, genre_id, description)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (title, director, release_year, duration, genre_id, description))
        self.conn.commit()
        return self.cursor.lastrowid

    def update_film(self, film_id, title, director, release_year, duration, genre_name, description):
        genre_id = self.get_genre_id_by_name(genre_name)

        self.cursor.execute('''
            UPDATE films 
            SET title = ?, director = ?, release_year = ?, duration = ?, 
                genre_id = ?, description = ?
            WHERE id = ?
        ''', (title, director, release_year, duration, genre_id, description, film_id))
        self.conn.commit()

    def delete_film(self, film_id):
        self.cursor.execute('DELETE FROM films WHERE id = ?', (film_id,))
        self.conn.commit()

    def get_film_by_id(self, film_id):
        self.cursor.execute('''
            SELECT f.id, f.title, f.director, f.release_year, f.duration, 
                   g.name as genre_name, f.description
            FROM films f
            LEFT JOIN genres g ON f.genre_id = g.id
            WHERE f.id = ?
        ''', (film_id,))
        return self.cursor.fetchone()

    def get_table_columns(self):
        self.cursor.execute("PRAGMA table_info(films)")
        columns = self.cursor.fetchall()
        return [column['name'] for column in columns]

    def close(self):
        if self.conn:
            self.conn.close()

class FilmDialog(QDialog):
    def __init__(self, db, film_id=None):
        super().__init__()
        self.ui = Ui_FilmDialog()
        self.ui.setupUi(self)
        self.db = db
        self.film_id = film_id

        current_year = datetime.now().year
        self.ui.year_input.setMaximum(current_year)
        self.load_genres()

        self.ui.save_button.clicked.connect(self.save_film)
        self.ui.cancel_button.clicked.connect(self.reject)
        if film_id:
            self.load_film_data()

    def load_genres(self):
        genres = self.db.get_all_genres()
        for genre in genres:
            self.ui.genre_combo.addItem(genre['name'])

    def load_film_data(self):
        film = self.db.get_film_by_id(self.film_id)
        if film:
            self.ui.title_input.setText(film['title'])
            self.ui.director_input.setText(film['director'])
            self.ui.year_input.setValue(film['release_year'])
            self.ui.duration_input.setValue(film['duration'])
            self.ui.description_input.setPlainText(film['description'] if film['description'] else '')
            index = self.ui.genre_combo.findText(film['genre_name'])
            if index >= 0:
                self.ui.genre_combo.setCurrentIndex(index)

    def validate_input(self):
        title = self.ui.title_input.text().strip()
        director = self.ui.director_input.text().strip()
        duration = self.ui.duration_input.value()
        release_year = self.ui.year_input.value()
        current_year = datetime.now().year
        errors = []

        if not title:
            errors.append("Введите название фильма")
        if not director:
            errors.append("Введите имя режиссера")
        if duration <= 0:
            errors.append("Продолжительность должна быть положительным числом")
        if release_year > current_year:
            errors.append("Год выпуска не может быть в будущем")
        if release_year < 1895:
            errors.append("Год выпуска слишком ранний")
        return errors

    def save_film(self):
        errors = self.validate_input()
        if errors:
            QMessageBox.warning(self, "Ошибка валидации", "\n".join(errors))
            return

        title = self.ui.title_input.text().strip()
        director = self.ui.director_input.text().strip()
        release_year = self.ui.year_input.value()
        duration = self.ui.duration_input.value()
        genre_name = self.ui.genre_combo.currentText()
        description = self.ui.description_input.toPlainText().strip()

        try:
            if self.film_id:
                self.db.update_film(self.film_id, title, director, release_year, duration, genre_name, description)
                QMessageBox.information(self, "Успех", "Фильм успешно обновлен!")
            else:
                self.db.add_film(title, director, release_year, duration, genre_name, description)
                QMessageBox.information(self, "Успех", "Фильм успешно добавлен!")

            self.accept()

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Произошла ошибка при сохранении: {str(e)}")


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.db = Database()

        self.setup_table()

        self.ui.add_button.clicked.connect(self.add_film)
        self.ui.edit_button.clicked.connect(self.edit_film)
        self.ui.delete_button.clicked.connect(self.delete_film)
        self.ui.search_button.clicked.connect(self.search_films)
        self.ui.search_input.returnPressed.connect(self.search_films)
        self.load_films()

    def setup_table(self):
        columns = self.db.get_table_columns()
        headers = []
        column_mapping = {
            'id': 'ID',
            'title': 'Название',
            'director': 'Режиссер',
            'release_year': 'Год выпуска',
            'duration': 'Продолжительность (мин)',
            'genre_id': 'Жанр',
            'description': 'Описание'
        }

        for col in columns:
            headers.append(column_mapping.get(col, col))

        if 'genre_id' in columns:
            headers[headers.index('Жанр')] = 'Жанр'

        self.ui.films_table.setColumnCount(len(headers))
        self.ui.films_table.setHorizontalHeaderLabels(headers)
        self.ui.films_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.ui.films_table.setAlternatingRowColors(True)
        self.ui.films_table.setSelectionBehavior(self.ui.films_table.SelectRows)
        self.ui.films_table.setEditTriggers(self.ui.films_table.NoEditTriggers)
        self.ui.films_table.setColumnHidden(0, True)

    def load_films(self):
        films = self.db.get_all_films()
        self.display_films(films)

        self.ui.statusbar.showMessage(f"Загружено фильмов: {len(films)}")

    def display_films(self, films):
        self.ui.films_table.setRowCount(len(films))

        for row, film in enumerate(films):
            self.ui.films_table.setItem(row, 0, QTableWidgetItem(str(film['id'])))
            self.ui.films_table.setItem(row, 1, QTableWidgetItem(film['title']))
            self.ui.films_table.setItem(row, 2, QTableWidgetItem(film['director']))
            self.ui.films_table.setItem(row, 3, QTableWidgetItem(str(film['release_year'])))
            self.ui.films_table.setItem(row, 4, QTableWidgetItem(str(film['duration'])))
            self.ui.films_table.setItem(row, 5, QTableWidgetItem(film['genre_name']))
            description = film['description'] if film['description'] else ''
            self.ui.films_table.setItem(row, 6, QTableWidgetItem(description))

    def search_films(self):
        search_text = self.ui.search_input.text().strip()

        if not search_text:
            self.load_films()
            return
        films = self.db.search_films(search_text)
        self.display_films(films)
        self.ui.statusbar.showMessage(f"Найдено фильмов: {len(films)}")

    def get_selected_film_id(self):
        selected_items = self.ui.films_table.selectedItems()
        if not selected_items:
            return None
        return int(self.ui.films_table.item(selected_items[0].row(), 0).text())

    def add_film(self):
        dialog = FilmDialog(self.db)
        if dialog.exec() == QDialog.Accepted:
            self.load_films()

    def edit_film(self):
        film_id = self.get_selected_film_id()
        if not film_id:
            QMessageBox.warning(self, "Ошибка", "Выберите фильм для редактирования")
            return
        dialog = FilmDialog(self.db, film_id)
        if dialog.exec() == QDialog.Accepted:
            self.load_films()

    def delete_film(self):
        film_id = self.get_selected_film_id()
        if not film_id:
            QMessageBox.warning(self, "Ошибка", "Выберите фильм для удаления")
            return

        reply = QMessageBox.question(
            self, "Подтверждение удаления",
            "Вы уверены, что хотите удалить этот фильм?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                self.db.delete_film(film_id)
                self.load_films()
                QMessageBox.information(self, "Успех", "Фильм успешно удален!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Произошла ошибка при удалении: {str(e)}")

    def closeEvent(self, event):
        self.db.close()
        event.accept()

def main():
    app = QApplication(sys.argv)
    try:
        window = MainWindow()
        window.show()
    except sqlite3.OperationalError:
        QMessageBox.critical(None, "Ошибка",
                             "База данных films_db.sqlite не найдена!\n"
                             "Запустите create_database.py для создания базы данных.")
        return 1
    sys.exit(app.exec())

if __name__ == '__main__':
    main()