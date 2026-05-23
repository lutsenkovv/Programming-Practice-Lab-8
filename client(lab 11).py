import socket
import json
 
 
port = 25002
 
while True:
    print("\n--- Меню ---")
    print("1. Отримати заголовки та відфільтровані рядки (Завдання 1)")
    print("2. Застосувати Ч/Б фільтр до зображення (Завдання 2)")
    print("q. Вийти")
 
    choice = input("input msg (q to quit): ").strip().lower()
 
    if choice == "q":
        break
 
    # Новий сокет для кожного запиту 
    client_socket = socket.socket()
 
    try:
        client_socket.connect(("localhost", port))
 
        if choice == "1":
            url = input("Введіть URL: ").strip()
            regex = input("Введіть регулярний вираз: ").strip()

            #JSON дозволяє упакувати кілька полів в один рядок
            payload = json.dumps({
                "action": "fetch_text",
                "url": url,
                "regex": regex,
            })
 
            client_socket.sendall(payload.encode("utf-8"))
            # Сигналізуємо серверу кінець запиту
            client_socket.shutdown(socket.SHUT_WR)# сигнал "я все відправив"
 
            # Отримуємо відповідь повністю
            chunks = []
            while True:
                chunk = client_socket.recv(512)#читаємо по 512 байт
                if not chunk:# якщо отримали порожній шматок, це означає кінець відповіді
                    break
                chunks.append(chunk)# збираємо всі шматки
 
            result = json.loads(b"".join(chunks).decode("utf-8"))
 
            if result.get("status") == "error":
                print(f"[-] Помилка сервера: {result.get('message')}")
            else:
                print("\n--- ЗАГОЛОВКИ ---")
                for key, value in result.get("headers", {}).items():
                    print(f"  {key}: {value}")
 
                matched = result.get("matched_lines", [])
                total = result.get("total_matched", len(matched))
                show = min(10, len(matched))
                print(f"\n--- ЗНАЙДЕНІ РЯДКИ (показано {show} з {total}) ---")
                for line in matched[:10]:
                    print("  " + line[:120] + ("..." if len(line) > 120 else ""))
 
        elif choice == "2":
            default_img = "https://th.bing.com/th/id/R.65622f45abbd6f283fce7c5be0f92a86?rik=giyexyq3WmPg5g&pid=ImgRaw&r=0"
            img_url = input(f"Введіть URL зображення [Enter для стандартного]: ").strip() or default_img
 
            payload = json.dumps({"action": "filter_image", "url": img_url})
            client_socket.sendall(payload.encode("utf-8"))# відправляємо запит серверу
            client_socket.shutdown(socket.SHUT_WR)# сигнал "я все відправив"
 
            print("[*] Очікування обробленого зображення від сервера...")
 
            image_data = b""
            while True:
                chunk = client_socket.recv(512)#читаємо по 512 байт
                if not chunk:# якщо отримали порожній шматок, це означає кінець відповіді
                    break
                image_data += chunk
 
            if image_data.startswith(b"Error"):
                print(f"[-] Помилка сервера: {image_data.decode('utf-8')}")
            else:
                filename = "result_bw_image.jpg"
                with open(filename, "wb") as f:
                    f.write(image_data)
                print(f"[+] Успіх! Чорно-біле зображення збережено як '{filename}'")
 
        else:
            print("Невірний вибір. Спробуйте ще раз.")
 
    except ConnectionRefusedError:
        print("[-] Помилка: не вдалося підключитися. Перевірте, чи запущений сервер.")
    except Exception as e:
        print(f"[-] Помилка: {e}")
    finally:
        client_socket.close()
#https://en.wikipedia.org/wiki/Python_(programming_language)