class ModeService:

    SINGLE = "single"
    MULTI = "multi"

    def __init__(self):

        self.mode = self.SINGLE
        self.shift_pressed = False

    def set_single(self):
        self.mode = self.SINGLE

    def set_multi(self):
        self.mode = self.MULTI

    def is_single(self):
        return self.mode == self.SINGLE

    def is_multi(self):
        return self.mode == self.MULTI

    def shift_down(self):
        self.shift_pressed = True

    def shift_up(self):
        self.shift_pressed = False

    def shift(self):
        return self.shift_pressed