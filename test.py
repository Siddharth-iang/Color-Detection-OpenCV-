import cv2

video = cv2.VideoCapture(0)
video.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
video.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

while True:
    ret, frame = video.read()
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    height, width, _ = frame.shape

    cy = int(height/2)
    cx = int(width/2)

    pixel_center = hsv_frame[cy, cx]
    hue_value = pixel_center[0]
    sat_value = pixel_center[1]
    val_value = pixel_center[2]
    

    color = "UNDEFINED"

    if hue_value < 5 or hue_value > 170:
        color = "RED"
    elif hue_value < 22:
        color = "ORANGE"
    elif hue_value < 33:
        color = "YELLOW"
    elif hue_value < 78:
        color = "GREEN"
    elif hue_value < 100:
        color = "CYAN"
    elif hue_value < 131:
        color = "BLUE"
    elif hue_value < 145:
        color = "VIOLET"
    elif hue_value < 170:
        color = "PINK"

    if val_value < 40 and sat_value < 50:
        color = "BLACK"
    elif val_value > 200 and sat_value < 30:
        color = "WHITE"
    elif 40 < val_value < 200 and sat_value < 50:
        color = "GRAY"
    elif 10 < hue_value < 20 and 100 < sat_value < 255 and 50 < val_value < 200:
        color = "BROWN"

    pixel_center_bgr = frame[cy, cx]
    b, g, r = int(pixel_center_bgr[0]), int(pixel_center_bgr[1]), int(pixel_center_bgr[2])
    cv2.putText(frame, color, (50, 50), 0, 1.5, (b, g, r), 2)
    cv2.circle(frame, (cx, cy), 5, (25, 25, 25), 3)

    cv2.imshow("frame", frame)
    key = cv2.waitKey(1)
    if key == 27:
        break

video.release()
cv2.destroyAllWindows()

#Blurring happens when a pixel gets the avg value of all the pixels around it