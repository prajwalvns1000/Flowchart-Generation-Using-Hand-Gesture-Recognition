import cv2
import numpy as np

def draw_symbol(canvas, gesture):
    h, w, _ = canvas.shape
    cx, cy = w // 2, h // 2

    if gesture == 1:
        cv2.ellipse(canvas, (cx, cy), (90, 45),
                    0, 0, 360, (255, 0, 0), 3)

    elif gesture == 2:
        cv2.rectangle(canvas,
                      (cx - 120, cy - 60),
                      (cx + 120, cy + 60),
                      (0, 255, 0), 3)

    elif gesture == 3:
        pts = np.array([
            [cx, cy - 80],
            [cx + 120, cy],
            [cx, cy + 80],
            [cx - 120, cy]
        ])
        cv2.polylines(canvas, [pts], True, (0, 0, 255), 3)

    elif gesture == 4:
        cv2.arrowedLine(canvas,
                        (cx - 150, cy),
                        (cx + 150, cy),
                        (255, 255, 0), 4)

    elif gesture >= 5:
        canvas[:] = (255, 255, 255)

    return canvas
