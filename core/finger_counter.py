class FingerCounter:

    def countFingers(self, landmarks, handType):

        fingers = []

        # THUMB
        if handType == "Right":

            if landmarks[4][1] < landmarks[3][1]:
                fingers.append(1)
            else:
                fingers.append(0)

        else:

            if landmarks[4][1] > landmarks[3][1]:
                fingers.append(1)
            else:
                fingers.append(0)

        # OTHER FINGERS
        tipIds = [8, 12, 16, 20]

        for tip in tipIds:

            if landmarks[tip][2] < landmarks[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        totalFingers = fingers.count(1)

        return totalFingers