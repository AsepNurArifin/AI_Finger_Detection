import pygame


class Speaker:

    def __init__(self):

        pygame.mixer.init()


    def speak(self, number):

        path = f"audio/{number}.mp3"

        pygame.mixer.music.stop()

        pygame.mixer.music.load(path)

        pygame.mixer.music.play()