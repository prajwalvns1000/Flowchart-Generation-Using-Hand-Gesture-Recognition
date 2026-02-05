import cv2
import numpy as np
import math

def detect_gesture(frame):
    # ROI
    roi = frame[100:400, 100:400]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    # Skin color range (works well indoors)
    lower_skin = np.array([0, 20, 70], dtype=np.uint8)
    upper_skin = np.array([20, 255, 255], dtype=np.uint8)

    mask = cv2.inRange(hsv, lower_skin, upper_skin)

    # Noise removal
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.dilate(mask, kernel, iterations=2)
    mask = cv2.GaussianBlur(mask, (5, 5), 100)

    contours, _ = cv2.findContours(
        mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE
    )

    if len(contours) == 0:
        return 0

    cnt = max(contours, key=cv2.contourArea)

    # Ignore small objects
    if cv2.contourArea(cnt) < 3000:
        return 0

    hull = cv2.convexHull(cnt, returnPoints=False)
    if hull is None:
        return 0

    defects = cv2.convexityDefects(cnt, hull)
    if defects is None:
        return 1

    finger_count = 0

    for i in range(defects.shape[0]):
        s, e, f, d = defects[i, 0]

        start = tuple(cnt[s][0])
        end = tuple(cnt[e][0])
        far = tuple(cnt[f][0])

        # Triangle sides
        a = math.dist(end, start)
        b = math.dist(far, start)
        c = math.dist(end, far)

        # Angle
        angle = math.acos((b*b + c*c - a*a) / (2*b*c))

        # Count finger if angle < 90 degrees
        if angle <= math.pi / 2:
            finger_count += 1

    return finger_count + 1
