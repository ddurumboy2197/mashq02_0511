class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    @area.setter
    def area(self, new_area):
        if self.height == 0:
            raise ValueError("Balandlik nol bo'lishi mumkin emas!")
        self.width = new_area / self.height


rect = Rectangle(10, 5)
print(rect.area)
rect.area = 100
print(rect.width)
print(rect.area)
