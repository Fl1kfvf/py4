import sqlite3
import os

def create_database():
    if os.path.exists('films_db.sqlite'):
        os.remove('films_db.sqlite')
    conn = sqlite3.connect('films_db.sqlite')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE genres (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    ''')
    cursor.execute('''
        CREATE TABLE films (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            director TEXT NOT NULL,
            release_year INTEGER NOT NULL,
            duration INTEGER NOT NULL,
            genre_id INTEGER,
            description TEXT,
            FOREIGN KEY (genre_id) REFERENCES genres (id)
        )
    ''')
    genres = [
        'Драма',
        'Комедия',
        'Боевик',
        'Фантастика',
        'Ужасы',
        'Мелодрама',
        'Триллер',
        'Детектив',
        'Приключения',
        'Анимация'
    ]

    for genre in genres:
        cursor.execute('INSERT INTO genres (name) VALUES (?)', (genre,))
    films = [
        ('Зеленая миля', 'Фрэнк Дарабонт', 1999, 189, 1, 'Драма о заключенном с сверхъестественными способностями'),
        ('Побег из Шоушенка', 'Фрэнк Дарабонт', 1994, 142, 1, 'История невиновного банкира в тюрьме'),
        ('Форрест Гамп', 'Роберт Земекис', 1994, 142, 1, 'Жизнь человека с низким IQ'),
        ('Криминальное чтиво', 'Квентин Тарантино', 1994, 154, 7, 'Несколько переплетающихся историй преступников'),
        ('Матрица', 'Братья Вачовски', 1999, 136, 4, 'Хакер узнает правду о реальности'),
        ('Назад в будущее', 'Роберт Земекис', 1985, 116, 4, 'Подросток путешествует во времени'),
        ('Король Лев', 'Роджер Аллерс', 1994, 88, 10, 'История львенка Симбы'),
    ]

    for film in films:
        cursor.execute('''
            INSERT INTO films (title, director, release_year, duration, genre_id, description)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', film)
    conn.commit()
    conn.close()
    print("База данных films_db.sqlite успешно создана!")

if __name__ == '__main__':
    create_database()