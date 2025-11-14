class RomanToInteger:
    def __init__(self, roman):
        self.roman = roman

    def convert(self):
        roman_values = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        total = 0
        i = 0

        while i < len(self.roman):
            # Nếu ký tự hiện tại nhỏ hơn ký tự tiếp theo → dạng trừ (IV, IX, XL,…)
            if i + 1 < len(self.roman) and roman_values[self.roman[i]] < roman_values[self.roman[i + 1]]:
                total += roman_values[self.roman[i + 1]] - roman_values[self.roman[i]]
                i += 2
            else:
                total += roman_values[self.roman[i]]
                i += 1

        return total


# Ví dụ sử dụng:
num = RomanToInteger("MCMXCIV")   # 1994
print(num.convert())
