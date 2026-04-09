class TypingBuffer:
    def __init__(self):
        self.text = ""

    def add_char(self, char: str):
        self.text += char

    def backspace(self):
        self.text = self.text[:-1]

    def reset(self) -> str:
        word = self.text
        self.text = ""
        return word

    def clear(self):
        """Prevents desync if the user clicks away."""
        self.text = ""