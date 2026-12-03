from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):

    @abstractmethod
    def calculate_perimeter(self):
        pass

    @abstractmethod
    def calculate_area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_perimeter(self):
        perimeter = 2 * pi * self.radius
        return perimeter

    def calculate_area(self):
        area = pi * self.radius ** 2
        return area

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def calculate_perimeter(self):
        perimeter = self.side * 4
        return perimeter

    def calculate_area(self):
        area = self.side ** 2
        return area

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_perimeter(self):
        perimeter = 2 * (self.height + self.width)
        return perimeter

    def calculate_area(self):
        area = self.width * self.height
        return area
