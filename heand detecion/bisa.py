import mediapipe as mp
import cv2

mpHands = mp.solutions.hands
mpDraw = mp.solutions.drawing_utils


class HandDetection:
    def __init__(self, max_num_hands=2, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.hands = mpHands.Hands(max_num_hands=max_num_hands, min_detection_confidence=min_detection_confidence,
                                   min_tracking_confidence=min_tracking_confidence)

    def findHands(self, image, handnumber=0, draw=False):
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