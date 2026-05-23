import socket
import json
import re
import requests
import cv2
import numpy as np
 
 
def process_text_request(url, regex_pattern):
    """Завдання 1: отримати заголовки та рядки"""
    print(f"[*] Завантаження тексту з: {url}")
 
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"}
    try:
        r = requests.get(url, headers=headers, timeout=10)
        r.raise_for_status()
    except requests.RequestException as e:
        return json.dumps({"status": "error", "message": str(e)}, ensure_ascii=False).encode("utf-8")
 
    # Заголовки відповіді
    headers = dict(r.headers)
 
    # Рядки, що відповідають регулярному виразу
    try:
        pattern = re.compile(regex_pattern)
    except re.error as e:
        return json.dumps({"status": "error", "message": f"Невірний regex: {e}"}, ensure_ascii=False).encode("utf-8")
 
    matched_lines = [line.strip() for line in r.text.splitlines() if pattern.search(line)]
 
    return json.dumps({
        "status": "success",
        "headers": headers,
        "matched_lines": matched_lines,
        "total_matched": len(matched_lines),
    }, ensure_ascii=False).encode("utf-8")
 
 
def process_image_request(image_url):
    """Завдання 2: завантажити зображення і повернути його у Ч/Б форматі."""
    print(f"[*] Завантаження зображення з: {image_url}")
 
    img_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"}
    try:
        r = requests.get(image_url, headers=img_headers, timeout=15)
        r.raise_for_status()
    except requests.RequestException as e:
        return f"Error: {e}".encode("utf-8")
 
    image_array = np.asarray(bytearray(r.content), dtype=np.uint8)# перетворює сирі байти в одновимірний масив чисел (від 0 до 255)
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)#декодує цей масив у повноцінну матрицю зображення
 
    if image is None:
        return b"Error: Cannot decode image"
 
    # Застосовуємо Ч/Б фільтр
    bw_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)#переводить кольорове зображення в (Ч/Б)
 
    success, encoded_image = cv2.imencode(".jpg", bw_image)#стискає матрицю назад у формат .jpg
    if success:
        return encoded_image.tobytes()
    return b"Error: Cannot encode image"
 
 
#Основна логіка сервера
sock = socket.socket() # створюємо сокет
 
port = 25002
print("starting up on port", port)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)# дозволяємо повторне використання адреси
sock.bind(("localhost", port)) # прив'язуємо сокет до адреси та порту
sock.listen(1) # починаємо слухати вхідні з'єднання
 
while True:
    print("waiting for a connection")
    connection, client_address = sock.accept()# чекаємо клієнта
 
    try:
        print("connection from", client_address)
 
        #читаємо всі шматки
        chunks = []
        while True:
            data = connection.recv(512)
            if not data:
                break
            chunks.append(data)
 
        raw = b"".join(chunks) # об'єднуємо всі отримані шматки в один байтовий рядок
        if not raw:
            continue
 
        request_data = json.loads(raw.decode("utf-8"))# перетворює байти (числа в пам'яті) назад у звичайний читабельний текст
        action = request_data.get("action")# визначаємо, яку дію хоче клієнт
        print("Data:", request_data)
 
        if action == "fetch_text":
            url = request_data.get("url", "")
            regex = request_data.get("regex", "")
            response_bytes = process_text_request(url, regex)
            connection.sendall(response_bytes)
 
        elif action == "filter_image":
            image_url = request_data.get("url", "")
            response_bytes = process_image_request(image_url)
            connection.sendall(response_bytes)
 
        else:
            error_msg = json.dumps({"status": "error", "message": "Unknown action"}).encode("utf-8")
            connection.sendall(error_msg)
 
    except Exception as e:
        print(f"[-] Помилка: {e}")
    finally:
        connection.close()# закриваємо з'єднання з клієнтом
 
sock.close()