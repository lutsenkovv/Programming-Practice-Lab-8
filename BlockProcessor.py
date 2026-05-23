import sqlite3
import time

DB_FILE = 'blockchain.db'
POLL_INTERVAL = 3  # Інтервал перевірки в секундах

class BlockProcessor:
    def __init__(self, db_file):
        self.db_file = db_file

    def get_record_data(self, cursor, table_name, record_id):
        #Витягує фактичні дані запису з відповідної таблиці
        try:
            cursor.execute(f"SELECT data FROM {table_name} WHERE id = ?", (record_id,))
            row = cursor.fetchone()
            return row[0] if row else None
        except sqlite3.OperationalError:
            return None

    def process_chain_logic(self, entity_type, record_id, data):
        # основна логіка ланцюжкової обробки
        print(f"[Обробка] Тип: {entity_type} | ID: {record_id} | Дані: {data}")
        # Виконання перевірок
        time.sleep(0.5) 

    def run(self):
        print(f"BlockProcessor запущено. Очікування нових подій...")
        while True:
            with sqlite3.connect(self.db_file) as conn:
                cursor = conn.cursor()
                
                # Вибираємо лише необроблені події
                cursor.execute("""
                    SELECT event_id, type, record_id 
                    FROM event_stream 
                    WHERE status = 'new' 
                    ORDER BY event_id ASC
                """)#запит гарантує, що події оброблятимуться в тому порядку, в якому вони надійшли
                events = cursor.fetchall()

                for event_id, entity_type, record_id in events:
                    # Отримуємо дані
                    data = self.get_record_data(cursor, entity_type, record_id)
                    
                    if data:
                        self.process_chain_logic(entity_type, record_id, data)
                    else:
                        print(f"[Попередження] Запис {record_id} у таблиці {entity_type} не знайдено.")

                    #Позначаємо запис як оброблений
                    cursor.execute(
                        "UPDATE event_stream SET status = 'processed' WHERE event_id = ?", 
                        (event_id,)
                    )
                
                conn.commit()
            
            # Чекаємо перед наступним опитуванням
            time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    processor = BlockProcessor(DB_FILE)
    processor.run()