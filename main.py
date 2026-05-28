import cv2
import time

from core.hand_detector import HandDetector
from core.finger_counter import FingerCounter
from core.speech import Speaker


# =========================
# CAMERA
# =========================

cap = cv2.VideoCapture(0)
if not cap.isOpened():

    print("Cannot access webcam")

    exit()


# =========================
# DETECTOR
# =========================

detector = HandDetector(maxHands=2)

counter = FingerCounter()

speaker = Speaker()

# =========================
# STABILIZATION VARIABLES
# =========================

prevNumber = -1

counterFrames = 0

stableNumber = -1


# =========================
# SPEECH VARIABLES
# =========================

lastSpokenNumber = -1

lastSpeakTime = 0

STABILITY_FRAMES = 5

SPEECH_COOLDOWN = 2

prevTime = time.time()
# =========================
# MAIN LOOP
# =========================
def countTotalFingers(allHands):

    totalFingers = 0

    for hand in allHands:

        lmList = hand["lmList"]

        handType = hand["type"]

        fingers = counter.countFingers(
            lmList,
            handType
        )

        totalFingers += fingers
    
    return totalFingers

while True:

    success, frame = cap.read()
    currentTime = time.time()

    fps = 1 / (currentTime - prevTime)

    prevTime = currentTime

    if not success:
        break


    # mirror webcam
    frame = cv2.flip(frame, 1)


    # detect hand
    frame = detector.findHands(frame)


    # get all hands
    allHands = detector.findAllHands(frame)

    totalFingers = countTotalFingers(
        allHands
    )
    # =========================
    # STABILIZATION
    # =========================

    if totalFingers == prevNumber:

        counterFrames += 1

    else:

        counterFrames = 0


    prevNumber = totalFingers


    if counterFrames > STABILITY_FRAMES:

        stableNumber = totalFingers


    # =========================
    # SPEECH SYSTEM
    # =========================

    if (
        stableNumber != lastSpokenNumber
        and
        currentTime - lastSpeakTime > SPEECH_COOLDOWN
    ):
        speaker.speak(stableNumber)

        lastSpokenNumber = stableNumber

        lastSpeakTime = currentTime


    # =========================
    # DISPLAY
    # =========================
    cv2.rectangle(
        frame,
        (10, 10),
        (260, 120),
        (40, 40, 40),
        -1
    )

    # title
    cv2.putText(
        frame,
        'AI Finger Detection',
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f'Finger: {stableNumber}',
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 255),
        2
    )
    cv2.putText(
        frame,
        f'FPS: {int(fps)}',
        (20, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.imshow(
        "AI Finger Detection System",
        frame
    )


    key = cv2.waitKey(1)

    if key == 27:
        break


cap.release()

cv2.destroyAllWindows()