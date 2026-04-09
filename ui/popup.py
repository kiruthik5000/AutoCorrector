import tkinter as tk
import pyautogui
from core.replacer import replace_word
import config


class AutocorrectUI:
    def __init__(self, master):
        self.master = master
        self.window = tk.Toplevel(master)

        # Borderless, topmost, and slightly transparent for a modern Windows feel
        self.window.overrideredirect(True)
        self.window.attributes("-topmost", True)
        self.window.attributes("-alpha", 0.95)
        self.window.configure(bg=config.BG_COLOR)

        self.window.withdraw()

        self.current_word = ""
        self.buttons = []

        self.header_label = tk.Label(
            self.window,
            text="",
            bg=config.BG_COLOR,
            fg="#FFA07A",  # Light salmon error indicator
            font=config.FONT_MAIN,
            padx=12,
            pady=6
        )
        self.header_label.pack(fill="x")

        self.frame = tk.Frame(self.window, bg=config.BG_COLOR)
        self.frame.pack(fill="both", expand=True)

    def show(self, word, suggestions):
        self.current_word = word
        self.header_label.config(text=f"Typo: {word}")

        for btn in self.buttons:
            btn.destroy()
        self.buttons.clear()

        for suggestion in suggestions:
            btn = tk.Button(
                self.frame,
                text=suggestion,
                bg=config.BG_COLOR,
                fg=config.FG_COLOR,
                font=config.FONT_SUGGEST,
                relief="flat",
                activebackground=config.HOVER_COLOR,
                activeforeground=config.FG_COLOR,
                highlightthickness=0,
                bd=0,
                cursor="hand2",
                command=lambda s=suggestion: self.on_select(s)
            )
            btn.pack(fill="x", padx=2, pady=1)
            self.buttons.append(btn)

        ignore_btn = tk.Button(
            self.frame,
            text="Ignore",
            bg=config.BG_COLOR,
            fg="#999999",
            font=config.FONT_SUGGEST,
            relief="flat",
            activebackground=config.HOVER_COLOR,
            activeforeground="#FFFFFF",
            highlightthickness=0,
            bd=0,
            cursor="hand2",
            command=lambda: self.on_select(None)
        )
        ignore_btn.pack(fill="x", padx=2, pady=2)
        self.buttons.append(ignore_btn)

        # Spawn near the mouse cursor
        x, y = pyautogui.position()
        self.window.geometry(f"+{x + 20}+{y + 20}")

        self.window.deiconify()

    def on_select(self, choice):
        self.window.withdraw()

        if choice is not None:
            import threading
            threading.Thread(
                target=replace_word,
                args=(self.current_word, choice),
                daemon=True
            ).start()