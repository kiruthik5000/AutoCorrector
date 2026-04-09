from pynput import keyboard, mouse
from core.buffer import TypingBuffer
from core.spell import get_suggestions
import config

buffer = TypingBuffer()
ui_queue = None


def on_press(key):
    if config.IS_REPLACING:
        return

    try:
        if hasattr(key, 'char') and key.char is not None:
            if key.char.isalnum() or key.char in "'-":
                buffer.add_char(key.char)
            else:
                buffer.clear()

    except AttributeError:
        if key == keyboard.Key.space or key == keyboard.Key.enter:
            word = buffer.reset()
            if word.strip():
                suggestions = get_suggestions(word)
                if suggestions and ui_queue:
                    ui_queue.put((word, suggestions))

        elif key == keyboard.Key.backspace:
            buffer.backspace()

        elif key in [keyboard.Key.up, keyboard.Key.down, keyboard.Key.left, keyboard.Key.right]:
            buffer.clear()


def on_click(x, y, button, pressed):
    if pressed and not config.IS_REPLACING:
        buffer.clear()


def start_listener(queue_reference):
    global ui_queue
    ui_queue = queue_reference

    keyboard_listener = keyboard.Listener(on_press=on_press)
    mouse_listener = mouse.Listener(on_click=on_click)

    keyboard_listener.start()
    mouse_listener.start()

    keyboard_listener.join()
    mouse_listener.join()