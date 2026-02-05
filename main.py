import cv2
import numpy as np
from gesture_recognition import detect_gesture
from flowchart_draw import draw_symbol

cap = cv2.VideoCapture(0)
canvas = np.ones((500, 700, 3), dtype="uint8") * 255

last_gesture = 0
hold_count = 0
HOLD_THRESHOLD = 25   # ~1 second (depends on camera FPS)
gesture_locked = False

print("Hold gesture to draw symbol")
print("5 fingers = EXIT")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    gesture = detect_gesture(frame)

    # ROI box
    cv2.rectangle(frame, (100, 100), (400, 400), (0, 255, 0), 2)

    # ---------- GESTURE HOLD LOGIC ----------
    if gesture == last_gesture and gesture != 0:
        hold_count += 1
    else:
        hold_count = 0
        gesture_locked = False
        last_gesture = gesture

    # ---------- REGISTER SYMBOL (1–4) ----------
    if (
        1 <= gesture <= 4 and
        hold_count >= HOLD_THRESHOLD and
        not gesture_locked
    ):
        canvas = draw_symbol(canvas, gesture)
        gesture_locked = True
        hold_count = 0

    # ---------- EXIT (5 fingers) ----------
    if gesture == 5:
        print("Exit gesture detected. Closing application...")
        break

    # ---------- DISPLAY ----------
    cv2.putText(frame, f"Detected Gesture: {gesture}",
                (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.putText(frame, "Hold hand steady to register",
                (10, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

    cv2.putText(frame,
                "1-Start  2-Process  3-Decision  4-Arrow  5-Exit",
                (10, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 150, 0), 2)

    cv2.imshow("Hand Gesture Detection", frame)
    cv2.imshow("Flowchart Generator", canvas)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
