class InputOutString:
    def __init__(self):
        self.s = ""

    def get_String(self):
        self.s = input("Nhập chuỗi: ")

    def print_String(self):
        print(self.s.upper())

strObj = InputOutString()
strObj.get_String()
strObj.print_String()
