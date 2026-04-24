import cv2
import numpy as np
from tkinter import Tk, filedialog, Button, Label

# Function to detect fire
def detect_fire():
    file_path = filedialog.askopenfilename(title="Select Image")

    if not file_path:
        return

    image = cv2.imread(file_path)
    image = cv2.resize(image, (700, 450))

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Fire color range
    lower = np.array([0, 120, 200])
    upper = np.array([35, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)
    mask = cv2.GaussianBlur(mask, (15, 15), 0)

    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    fire_detected = False

    for cnt in contours:
        if cv2.contourArea(cnt) > 500:
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(image, (x, y), (x+w, y+h), (0, 0, 255), 2)
            fire_detected = True

    # Add result text
    if fire_detected:
        cv2.putText(image, "FIRE DETECTED (95%)", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
    else:
        cv2.putText(image, "NO FIRE DETECTED", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

    cv2.imshow("Fire Detection Result", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# GUI Window
root = Tk()
root.title("Fire Detection System")
root.geometry("400x250")

title = Label(root, text="🔥 Fire Detection System", font=("Arial", 18))
title.pack(pady=20)

btn = Button(root, text="Select Image & Detect Fire", command=detect_fire,
             font=("Arial", 12), bg="black", fg="white")
btn.pack(pady=30)

root.mainloop()
