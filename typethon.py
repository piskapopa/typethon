class StatType():
    def __init__(self, val):
        self.val = val
        self.type = type(val)
    def __setattr__(self, n, val):
        if type(val) == self.type:
            self.val = val
        else:
            raise TypeError("Class of StatType object don't should change")