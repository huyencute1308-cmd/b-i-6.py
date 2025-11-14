class Circle(object):
    def __init__(self, r):
        self.radius = r

    def area(self):
        return self.radius ** 2 * 3.14

# Tạo đối tượng hình tròn bán kính 2
aCircle = Circle(2)

# In diện tích
print(aCircle.area())
