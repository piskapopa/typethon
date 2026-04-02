class StatType():
    def __init__(self, val):
        self.__dict__["val"] = val
        self.__dict__["typ"] = type(val)
    def __setattr__(self, n, val):
        if n == "val":
            if type(val) == self.typ:
                self.__dict__["val"] = val
            else:
                raise TypeError("Class of StatType object don't should change")
        else:
            self.__dict__[n] = val
class Const():
    def __init__(self, val):
        self.__dict__["val"] = val
    def __setattr__(self, name, value):
        raise TypeError("Const is immutable")