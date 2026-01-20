import cv2
from matplotlib import pyplot as plt

vid_capture = cv2.VideoCapture('cat.mp4')

frame_width = int(vid_capture.get(3))
frame_height = int(vid_capture.get(4))
frame_size = (frame_width, frame_height)
fps = 20

output = cv2.VideoWriter('output_video_cat.avi', cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'), 20, frame_size)

while(vid_capture.isOpened()):
    ret, frame = vid_capture.read()
    if ret == True:
        output.write(frame)
    else:
        print('Stream disconnected')
        break
    

vid_capture.release()
output.release()
