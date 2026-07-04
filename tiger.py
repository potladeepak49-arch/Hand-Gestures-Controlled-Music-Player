import cv2
import mediapipe as mp
import pyautogui
import time

cap = cv2.VideoCapture(0)

drawing = mp.solutions.drawing_utils
hands = mp.solutions.hands

# 🎯 Balanced precision (adaptive later)
hand_obj = hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

frame_counter = 0
process_every_n = 2  # Process every 2 frames

start_init = False
prev = -1

def count_fingers(lst):
    cnt = 0
    thresh = (lst.landmark[0].y*100 - lst.landmark[9].y*100)/2

    if (lst.landmark[5].y*100 - lst.landmark[8].y*100) > thresh:  # Index
        cnt += 1
    if (lst.landmark[9].y*100 - lst.landmark[12].y*100) > thresh: # Middle
        cnt += 1
    if (lst.landmark[13].y*100 - lst.landmark[16].y*100) > thresh: # Ring
        cnt += 1
    if (lst.landmark[17].y*100 - lst.landmark[20].y*100) > thresh: # Little
        cnt += 1
    if (lst.landmark[5].x*100 - lst.landmark[4].x*100) > 6:        # Thumb
        cnt += 1

    return cnt

while True:
    ret, frm = cap.read()
    if not ret:
        break

    frm = cv2.resize(frm, (320, 240))  # Resize to reduce processing load
    frm = cv2.flip(frm, 1)
    
    frame_counter += 1

    if frame_counter % process_every_n == 0:
        res = hand_obj.process(cv2.cvtColor(frm, cv2.COLOR_BGR2RGB))

        if res.multi_hand_landmarks:
            hand_keyPoints = res.multi_hand_landmarks[0]
            cnt = count_fingers(hand_keyPoints)

            if not(prev == cnt):
                end_time = time.time()

                if not(start_init):
                    start_time = end_time
                    start_init = True
                elif (end_time - start_time) > 0.2:  # Debounce
                    if cnt == 0:
                        pyautogui.hotkey('shift', 'n')   # Next track
                    elif cnt == 1:
                        pyautogui.press("up")            # Volume up
                    elif cnt == 2:
                        pyautogui.press("j")             # Seek backward 10s
                    elif cnt == 3:
                        pyautogui.press("l")             # Seek forward 10s
                    elif cnt == 4:
                        pyautogui.press("down")          # Volume down
                    elif cnt == 5:
                        pyautogui.press("k")             # Play/Pause

                    prev = cnt
                    start_init = False

            # Draw landmarks
            drawing.draw_landmarks(frm, hand_keyPoints, hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Gesture Music Control", frm)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
