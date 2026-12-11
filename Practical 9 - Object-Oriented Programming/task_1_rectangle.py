class Rectangle:
    def __init__(self, length, width):
        if length < 0 or width < 0:
            raise ValueError("Rectangle dimensions cannot be negative.")
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


def read_dimension(prompt):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Enter a non-negative number.")
            continue
        if value < 0:
            print("Enter a non-negative number.")
            continue
        return value


length = read_dimension("Length: ")
width = read_dimension("Width: ")
try:
    rectangle = Rectangle(length, width)
except ValueError as error:
    raise SystemExit(str(error))
print(f"Area: {rectangle.area():g}")
print(f"Perimeter: {rectangle.perimeter():g}")
