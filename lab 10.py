import cv2
import numpy as np
import time
import multiprocessing
from concurrent.futures import ThreadPoolExecutor

image = np.random.randint(0, 256, (2000, 2000, 3), dtype=np.uint8) #створює кольорове зображення заповнюється випадковими числам від 0 до 255.
NUM_TASKS = 24

def process_image(task_id):
    result = image.copy()# створює копію зображення, щоб не змінювати оригінал
    for _ in range(5):
        result = cv2.GaussianBlur(result, (15, 15), 0)
    return task_id

def init_worker(img): #тільки для багатопроцесорності
    global image
    image = img

def run_sequential(): #працює лише одним ядром
    start = time.time()
    for i in range(NUM_TASKS):
        process_image(i)
    return time.time() - start

def run_threading(): #створює стільки потоків, скільки ядер має процесор
    start = time.time()
    with ThreadPoolExecutor(max_workers=multiprocessing.cpu_count()) as ex:
        list(ex.map(process_image, range(NUM_TASKS)))
    return time.time() - start

def run_multiprocessing():
    start = time.time()
    with multiprocessing.Pool(
        initializer=init_worker, #уникнути зайвого копіювання зображення
        initargs=(image,)
    ) as pool:
        pool.map(process_image, range(NUM_TASKS))
    return time.time() - start

# для відндовс дуже важливо
if __name__ == '__main__':
    print(f"CPU ядер: {multiprocessing.cpu_count()}") #CPU-bound (обмежені швидкістю процесора)
    print(f"Початок тестування ({NUM_TASKS} задач)...")
    print("-" * 40)

    print(f"1. Послідовно:              {run_sequential():.2f} сек")
    print(f"2. threading:         {run_threading():.2f} сек")
    print(f"3. multiprocessing:   {run_multiprocessing():.2f} сек")