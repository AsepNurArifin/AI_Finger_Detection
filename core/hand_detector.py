import cv2
import mediapipe as mp


class HandDetector:
    def __init__(
        self,
        mode=False,
        maxHands=2,
        detectionCon=0.7,
        trackCon=0.7
    ):

        self.mode = mode
        self.maxHands = maxHands
        self.detectionCon = detectionCon
        self.trackCon = trackCon

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.maxHands,
            min_detection_confidence=self.detectionCon,
            min_tracking_confidence=self.trackCon
        )

        self.mpDraw = mp.solutions.drawing_utils

    def findHands(self, frame, draw=True):

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(rgb_frame)

        if self.results.multi_hand_landmarks:

            for handLms in self.results.multi_hand_landmarks:

                if draw:
                    self.mpDraw.draw_landmarks(
                        frame,
                        handLms,
                        self.mpHands.HAND_CONNECTIONS
                    )

        return frame

    def findPosition(self, frame, handNo=0):

        landmarkList = []

        if self.results.multi_hand_landmarks:

            myHand = self.results.multi_hand_landmarks[handNo]

            for id, lm in enumerate(myHand.landmark):

                h, w, c = frame.shape

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                landmarkList.append([id, cx, cy])

        return landmarkList
    
    def getHandType(self):

        if self.results.multi_handedness:

            for handType in self.results.multi_handedness:

                label = handType.classification[0].label

                return label

        return None
    
    def findAllHands(self, frame):

        allHands = []

        if self.results.multi_hand_landmarks:

            for handIndex, handLms in enumerate(
                self.results.multi_hand_landmarks
            ):

                handData = {}

                landmarkList = []

                for id, lm in enumerate(handLms.landmark):

                    h, w, c = frame.shape

                    cx = int(lm.x * w)
                    cy = int(lm.y * h)

                    landmarkList.append([id, cx, cy])

                handType = self.results.multi_handedness[
                    handIndex
                ].classification[0].label

                handData["lmList"] = landmarkList
                handData["type"] = handType

                allHands.append(handData)

        return allHands