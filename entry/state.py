class EntryState:
    def __init__(self):
        self.current_zone = 0
        self.attempt = 0

    def reset(self):
        self.current_zone = 0
        self.attempt = 0
