class Animal:
    def speak(self):
        print("Animal makes a sound.")


class Dog(Animal):
    def speak(self):
        print("Woof!")


class Cat(Animal):
    def speak(self):
        print("Meow!")


for animal in (Animal(), Dog(), Cat()):
    animal.speak()
