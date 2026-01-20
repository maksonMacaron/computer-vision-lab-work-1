import cv2

vid_capture = cv2.VideoCapture('cat.mp4')

if not vid_capture.isOpened():
    print("Ошибка открытия видеофайла")
    exit()

frame_number = 0

while vid_capture.isOpened():
    ret, frame = vid_capture.read()
    if not ret:
        break

    frame_number += 1

    if 100 <= frame_number <= 500:
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        filename = f"frames_gray/frame_{frame_number}.png"
        cv2.imwrite(filename, gray_frame)
    if frame_number > 500:
        break


vid_capture.release()
