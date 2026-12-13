import cv2
import os

video = cv2.VideoCapture("Snapchat-793643633.mp4")

os.makedirs("images", exist_ok=True)

count = 0

while True:
    ret, frame = video.read()

    if not ret:
        break

    cv2.imwrite(f"images/frame_{count}.jpg", frame)

    count += 1

video.release()

print("Done!")
print("Total images:", count)