class Animal:
    def __init__(self, name: str, is_hungry: bool) -> None:
        self.name = name
        self.is_hungry = is_hungry

    def feed(self) -> int:
        if self.is_hungry:
            self.is_hungry = False
            print(f"{self.name} is fed")
            return 1
        print("I'm not hungry")
        return 0


class Dog(Animal):
    pass


class Cat(Animal):
    pass


def feed_animals(animals: list) -> int:
    return sum(animal.feed() for animal in animals)
