import cv2


class UIManager:

    def drawPanel(
        self,
        frame,
        stableNumber,
        fps
    ):

        cv2.rectangle(
            frame,
            (10, 10),
            (250, 110),
            (40, 40, 40),
            -1
        )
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
            (20, 65),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f'FPS: {int(fps)}',
            (20, 105),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        return frame