class ReverseWords:
    def __init__(self, text):
        self.text = text

    def reverse(self):
        words = self.text.split()     # Tách các từ
        words.reverse()               # Đảo ngược danh sách
        return " ".join(words)        # Ghép lại thành chuỗi


# Ví dụ sử dụng
s = ReverseWords("hello .py")
print(s.reverse())
