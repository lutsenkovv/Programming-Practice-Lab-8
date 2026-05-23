import sqlite3 #безпечно покласти дані в базу
import csv
import sys
import os
#записує дані та створює сигнал у таблиці event_stream
DB_FILE = 'blockchain.db'

def init_db():
    #створення таблиць
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        # Основні таблиці 
        cursor.execute("CREATE TABLE IF NOT EXISTS blocks (id INTEGER PRIMARY KEY AUTOINCREMENT, data TEXT)")
        cursor.execute("CREATE TABLE IF NOT EXISTS votes (id INTEGER PRIMARY KEY AUTOINCREMENT, data TEXT)")
        cursor.execute("CREATE TABLE IF NOT EXISTS persons (id INTEGER PRIMARY KEY AUTOINCREMENT, data TEXT)")
        cursor.execute("CREATE TABLE IF NOT EXISTS sources (id INTEGER PRIMARY KEY AUTOINCREMENT, data TEXT)")
        
        # Таблиця потоку подій з полем status для позначення оброблених записів
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS event_stream (
                event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                record_id INTEGER NOT NULL,
                status TEXT DEFAULT 'new'
            )
        """)
        conn.commit()

def insert_record(table_name, data_value):
    #Вставляє запис у вказану таблицю та додає подію в event_stream
    valid_tables = ['blocks', 'votes', 'persons', 'sources']
    if table_name not in valid_tables:
        print(f"Помилка: Таблиця {table_name} не підтримується.")
        return

    with sqlite3.connect(DB_FILE) as conn:#Якщо вставка в основну таблицю пройде успішно, але вставка в event_stream впаде з помилкою, зміни не збережуться
        cursor = conn.cursor()
        
        #Вставка в основну таблицю
        cursor.execute(f"INSERT INTO {table_name} (data) VALUES (?)", (data_value,))
        record_id = cursor.lastrowid #отримує ID щойно створеного запису, щоб передати його в потік подій
        
        #Вставка в event_stream
        cursor.execute(
            "INSERT INTO event_stream (type, record_id) VALUES (?, ?)", 
            (table_name, record_id)
        )
        conn.commit()
        print(f"Успішно додано: {table_name} (ID: {record_id})")

def process_csv(filepath, table_name):
    #Масове завантаження даних з CSV файлу
    if not os.path.exists(filepath):
        print(f"Файл {filepath} не знайдено")
        return

    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        count = 0
        for row in reader:
            if not row: continue
            # Припускаємо, що перший стовпець це дані
            insert_record(table_name, row[0])
            count += 1
        print(f"Завантажено {count} записів з {filepath} у таблицю {table_name}.")

def interactive_mode():
    print("Інтерактивний режим. Для виходу введіть 'exit'.")
    while True:
        table = input("Введіть назву таблиці (blocks, votes, persons, sources): ").strip().lower()
        if table == 'exit': break
        
        data = input(f"Введіть дані для таблиці '{table}': ").strip()
        if data == 'exit': break
        
        insert_record(table, data)

if __name__ == "__main__":
    init_db()
    
    if len(sys.argv) == 3:
        # Режим CSV
        csv_file = sys.argv[1]
        target_table = sys.argv[2]
        process_csv(csv_file, target_table)
    else:
        interactive_mode()