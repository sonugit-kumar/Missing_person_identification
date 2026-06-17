import winsound
import time


def play_alert():

    for _ in range(3):

        winsound.Beep(1200, 700)

        time.sleep(0.3)

    print("MISSING PERSON DETECTED")