import cv2
import mediapipe as mp

mpHands = mp.solutions.hands
mpDraw = mp.solutions.drawing_utils

class HandDetection:
    def __init__(self, max_num_hands=2, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.hands = mpHands.Hands(
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )

    def findHands(self, image, handnumber=0, draw=True):
        original_image = image
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.hands.process(image)
        landmarkList = []

        if results.multi_hand_landmarks:
            hand = results.multi_hand_landmarks[handnumber]
            for id, landmarks in enumerate(hand.landmark):
                imgH, imgW, imgC = original_image.shape
                xpos, ypos = int(landmarks.x * imgW), int(landmarks.y * imgH)
                landmarkList.append([id, xpos, ypos])
            if draw:
                mpDraw.draw_landmarks(original_image, hand, mpHands.HAND_CONNECTIONS)

        return landmarkList

# ...existing code...

if __name__ == "__main__":
    detector = HandDetection(1)
    cap = cv2.VideoCapture(0)
    prev_landmarks = None
    import time
    import numpy as np
    text_a = "TEKNIK INFORMATIKA"
    fade_duration = 1.0  # detik
    last_switch = time.time()
    fading = True
    fade_start = 1
    alpha = 0
    show_a = True
    
    text_b = "HAEKAL LAZIB DARI  "
    fade_duration = 1.0  # detik
    last_switch = time.time()
    fading = True
    fade_start = 1
    alpha = 0
    show_a = True

    #text = "saya haekal lazib dari prodi informatika "
    #x_pos = 0
    #speed = 5  # kecepatan berjalan

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        landmarkList = detector.findHands(frame)
        moving = False
        if prev_landmarks and landmarkList:
            for prev, curr in zip(prev_landmarks, landmarkList):
                if abs(prev[1] - curr[1]) > 10 or abs(prev[2] - curr[2]) > 10:
                    moving = True
                    break
        prev_landmarks = landmarkList if landmarkList else prev_landmarks

        # Tampilkan teks berjalan
        #frame_width = frame.shape[1]
        #cv2.putText(frame, text, (x_pos, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
       # x_pos -= speed
        #if x_pos < -cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)[0][0]:
          #  x_pos = frame_width

        # Fade effect
        now = time.time()
        if not fading and now - last_switch > 2:
            fading = True
            fade_start = now
        if fading:
            alpha = min((now - fade_start) / fade_duration, 1.0)
            overlay = frame.copy()
            if show_a:
                cv2.putText(overlay, text_a, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
                #cv2.putText(overlay, text_b, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 2, (0,255,0), 2)
                cv2.addWeighted(overlay, 1-alpha, frame,  alpha, 0, frame)
            else:
                cv2.putText(overlay, text_b, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
                #cv2.putText(overlay, text_b, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
                cv2.addWeighted(overlay,  alpha, frame, 1-alpha, 0, frame)
            if alpha >= 1.0:
                fading = False
                last_switch = now
                show_a = bool (not-show_a)
                show_b = bool (not-show_a)
        else:
            if moving:
                cv2.putText(frame, text_a, (30, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
            else:
                cv2.putText(frame, text_b, (30, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.imshow("Hand Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()