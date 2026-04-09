import pyautogui
import time
import config


def replace_word(old_word: str, new_word: str):
    config.IS_REPLACING = True

    # Tiny pause to let the Tkinter window close fully
    time.sleep(0.02)

    # Rapid backspace
    pyautogui.press('backspace', presses=len(old_word))

    # Type replacement
    pyautogui.write(new_word + " ", interval=0.005)

    config.IS_REPLACING = False