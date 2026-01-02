# ==============================
# AI Based SOS alert management
# ==============================


import cv2
import mediapipe as mp
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

SEQUENCE = ["open_palm", "thumb_in", "fist"]
current_step = 0

STEP_TIMEOUT = 5.0
step_start_time = None

gesture_buffer = []
BUFFER_SIZE = 3

# ---------------- GESTURE HELPERS ---------------- #

FINGER_TIPS = [8, 12, 16, 20]
FINGER_PIPS = [6, 10, 14, 18]

def fingers_extended(lm):
    return [lm[tip].y < lm[pip].y for tip, pip in zip(FINGER_TIPS, FINGER_PIPS)]

def thumb_out(lm):
    return abs(lm[4].x - lm[2].x) > 0.06

def is_open_palm(lm):
    f = fingers_extended(lm)
    return all(f) and thumb_out(lm)

def is_thumb_in(lm):
    f = fingers_extended(lm)
    thumb_folded = abs(lm[4].x - lm[3].x) < 0.03
    return all(f) and thumb_folded

def is_fist(lm):
    f = fingers_extended(lm)
    thumb_folded = abs(lm[4].x - lm[2].x) < 0.03
    return not any(f) and thumb_folded

def classify_single_frame(lm):
    if is_open_palm(lm): return "open_palm"
    if is_thumb_in(lm):  return "thumb_in"
    if is_fist(lm):      return "fist"
    return None

def stable_gesture(lm):
    g = classify_single_frame(lm)
    gesture_buffer.append(g)

    if len(gesture_buffer) > BUFFER_SIZE:
        gesture_buffer.pop(0)

    if len(gesture_buffer) == BUFFER_SIZE and \
       all(x == gesture_buffer[0] and x is not None for x in gesture_buffer):
        return gesture_buffer[0]

    return None

# ---------------- MAIN LOOP ---------------- #

cap = cv2.VideoCapture(0)
sos_done = False
sos_start_time = None   # <-- NEW
SOS_DISPLAY_TIME = 3.0  # <-- NEW

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)
    now = time.time()

    countdown_text = ""   # <-- NEW

    if result.multi_hand_landmarks:
        lm = result.multi_hand_landmarks[0].landmark
        detected = stable_gesture(lm)

        mp_draw.draw_landmarks(frame, result.multi_hand_landmarks[0],
                               mp_hands.HAND_CONNECTIONS)

        expected = SEQUENCE[current_step]

        # STEP LOGIC
        if current_step == 0:  # waiting for open palm
            if detected == "open_palm":
                print("[OK] Step 1 detected: open_palm")
                current_step = 1
                step_start_time = now

        elif current_step == 1:  # waiting for thumb_in
            time_left = STEP_TIMEOUT - (now - step_start_time)
            countdown_text = f"Thumb In: {int(time_left)}s"  # <-- NEW

            if detected == "thumb_in":
                print("[OK] Step 2 detected: thumb_in")
                current_step = 2
                step_start_time = now

            elif time_left <= 0:
                print("[TIMEOUT] No thumb_in detected. Resetting.")
                current_step = 0
                step_start_time = None

        elif current_step == 2:  # waiting for fist
            time_left = STEP_TIMEOUT - (now - step_start_time)
            countdown_text = f"Fist: {int(time_left)}s"  # <-- NEW

            if detected == "fist":
                print("\n=========== SOS DETECTED ===========\n")
                sos_done = True
                sos_start_time = now   # <-- NEW

            elif time_left <= 0:
                print("[TIMEOUT] No fist detected. Resetting.")
                current_step = 0
                step_start_time = None

    # ---------------- DISPLAY TEXT ---------------- #

    cv2.putText(frame, f"Waiting for: {SEQUENCE[current_step]}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

    # SHOW COUNTDOWN (only when waiting for next gesture)
    if countdown_text:  # <-- NEW
        color = (0, 255, 0) if int(time_left) > 1 else (0, 0, 255)  # green → red
        cv2.putText(frame, countdown_text, (20, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.1, color, 3)

    if sos_done:
        frame[:] = 0
        cv2.putText(frame, "SOS GESTURE DETECTED!", (70, 260),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 0, 255), 4)

        # Auto-clear after 3 seconds
        if now - sos_start_time > SOS_DISPLAY_TIME:
            sos_done = False
            current_step = 0
            step_start_time = None
            gesture_buffer.clear()  # <-- Clean buffer
            print("[INFO] Resuming detection...")

    cv2.imshow("SOS Gesture Detector", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
