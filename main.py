import threading
import queue
import tkinter as tk
import traceback  # Added for debugging
from core.listener import start_listener
from ui.popup import AutocorrectUI


def debug_listener(q):
    """Wrapper to catch and print silent background crashes."""
    try:
        start_listener(q)
    except Exception as e:
        print("\n" + "=" * 50)
        print("🚨 CRITICAL ERROR IN BACKGROUND THREAD 🚨")
        print("=" * 50)
        traceback.print_exc()
        print("=" * 50 + "\n")


if __name__ == '__main__':
    print("Windows Autocorrect System Running...")
    print("Waiting for keystrokes... (Press Ctrl+C in terminal to exit)")

    event_queue = queue.Queue()

    root = tk.Tk()
    root.withdraw()

    app_ui = AutocorrectUI(root)

    # Use the new debug_listener wrapper
    listener_thread = threading.Thread(
        target=debug_listener,
        args=(event_queue,),
        daemon=True
    )
    listener_thread.start()


    def check_queue():
        try:
            word, suggestions = event_queue.get_nowait()
            app_ui.show(word, suggestions)
        except queue.Empty:
            pass
        finally:
            root.after(50, check_queue)


    root.after(50, check_queue)
    root.mainloop()