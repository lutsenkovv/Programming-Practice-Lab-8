import cv2
import numpy as np

def process_image(image_path, action='blur'):
    image = cv2.imread(image_path)
    
    if image is None:
        print("Не вдалося завантажити зображення")
        return

    if action == 'blur':
        # розмір ядра (має бути непарним), 0 - стандартне відхилення
        result = cv2.GaussianBlur(image, (15, 15), 0)
        title = "Blurred Image"
        
    elif action == 'sharpen':
        gaussian_blur = cv2.GaussianBlur(image, (9, 9), 10.0)
        # Формула: result = original * 1.5 - blurred * 0.5
        result = cv2.addWeighted(image, 1.5, gaussian_blur, -0.5, 0)
        title = "Sharpened Image"
    
    else:
        print("Виберіть 'blur' або 'sharpen'")
        return

    cv2.imshow('Original', image)
    cv2.imshow(title, result)
    

# Використання:
#process_image('your_image.jpg', action='blur')
#process_image('your_image.jpg', action='sharpen')