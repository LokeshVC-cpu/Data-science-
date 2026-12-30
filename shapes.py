from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height / 2

if __name__ == '__main__':
    kinds = {'Rectangle': Rectangle, 'Square': Square, 'Triangle': Triangle}
    shapes = []
    for _ in range(int(input())):
        parts = input().split()
        shapes.append(kinds[parts[0]](*map(int, parts[1:])))
    total = 0
    for shape in shapes:
        print(type(shape).__name__, format(shape.area(), '.1f'))
        total += shape.area()
    print('Total:', format(total, '.1f'))
    try:
        Shape()
        print('Shape is not abstract')
    except TypeError:
        print('Shape is abstract')
