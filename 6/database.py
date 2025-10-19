import sqlite3
import hashlib
import os
from datetime import datetime
class Database:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.init_db()

    def connect(self):
        self.conn = sqlite3.connect('library.db')
        self.cursor = self.conn.cursor()

    def init_db(self):
        self.connect()

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER NOT NULL,
                genre TEXT NOT NULL,
                image_path TEXT,
                created_at TEXT NOT NULL
            )
        ''')

        self.add_user('admin', 'admin123')
        self.add_sample_books()
        self.conn.commit()
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def add_user(self, username, password):
        try:
            password_hash = self.hash_password(password)
            created_at = datetime.now().isoformat()
            self.cursor.execute(
                'INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)',
                (username, password_hash, created_at)
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def verify_user(self, username, password):
        password_hash = self.hash_password(password)
        self.cursor.execute(
            'SELECT * FROM users WHERE username = ? AND password_hash = ?',
            (username, password_hash)
        )
        return self.cursor.fetchone() is not None

    def user_exists(self, username):
        self.cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        return self.cursor.fetchone() is not None

    def get_all_books(self):
        self.cursor.execute('SELECT * FROM books ORDER BY title')
        return self.cursor.fetchall()

    def search_books_by_author(self, author):
        self.cursor.execute(
            'SELECT * FROM books WHERE author LIKE ? ORDER BY title',
            (f'%{author}%',)
        )
        return self.cursor.fetchall()

    def search_books_by_title(self, title):
        self.cursor.execute(
            'SELECT * FROM books WHERE title LIKE ? ORDER BY title',
            (f'%{title}%',)
        )
        return self.cursor.fetchall()

    def add_book(self, title, author, year, genre, image_path=None):
        created_at = datetime.now().isoformat()
        self.cursor.execute(
            'INSERT INTO books (title, author, year, genre, image_path, created_at) VALUES (?, ?, ?, ?, ?, ?)',
            (title, author, year, genre, image_path, created_at)
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def update_book(self, book_id, title, author, year, genre, image_path=None):
        self.cursor.execute(
            '''UPDATE books SET title = ?, author = ?, year = ?, genre = ?, image_path = ? 
               WHERE id = ?''',
            (title, author, year, genre, image_path, book_id)
        )
        self.conn.commit()

    def delete_book(self, book_id):
        self.cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
        self.conn.commit()

    def get_book_by_id(self, book_id):
        self.cursor.execute('SELECT * FROM books WHERE id = ?', (book_id,))
        return self.cursor.fetchone()

    def add_sample_books(self):
        # Проверяем, есть ли уже книги
        self.cursor.execute('SELECT COUNT(*) FROM books')
        if self.cursor.fetchone()[0] == 0:
            sample_books = [
                ('Война и мир', 'Лев Толстой', 1869, 'Роман', None),
                ('Преступление и наказание', 'Фёдор Достоевский', 1866, 'Роман', None),
                ('Мастер и Маргарита', 'Михаил Булгаков', 1967, 'Роман', None),
                ('1984', 'Джордж Оруэлл', 1949, 'Антиутопия', None),
                ('Гарри Поттер и философский камень', 'Джоан Роулинг', 1997, 'Фэнтези', None),
            ]

            created_at = datetime.now().isoformat()
            for book in sample_books:
                self.cursor.execute(
                    'INSERT INTO books (title, author, year, genre, image_path, created_at) VALUES (?, ?, ?, ?, ?, ?)',
                    (*book, created_at)
                )

    def close(self):
        if self.conn:
            self.conn.close()