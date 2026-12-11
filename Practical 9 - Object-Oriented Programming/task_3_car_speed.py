class Car:
    def __init__(self, speed=0):
        if speed < 0:
            raise ValueError("Starting speed cannot be negative.")
        self.speed = speed

    def accelerate(self, amount):
        if amount < 0:
            raise ValueError("Acceleration cannot be negative.")
        self.speed += amount

    def brake(self, amount):
        if amount < 0:
            raise ValueError("Braking amount cannot be negative.")
        self.speed = max(0, self.speed - amount)


def read_non_negative_number(prompt):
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


car = Car(read_non_negative_number("Starting speed: "))
car.accelerate(read_non_negative_number("Acceleration amount: "))
car.brake(read_non_negative_number("Braking amount: "))
print(f"Speed: {car.speed:g}")
