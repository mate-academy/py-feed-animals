class Animal:
    def __init__(self, is_hungry: bool, name: str) -> None:
        self.is_hungry = is_hungry
        self.name = name

    def feed(self) -> int:
        if self.is_hungry:
            self.is_hungry = False
            print(f"{self.name} is fed")
            return 1
        return 0


class Dog(Animal):
    def bring_slippers(self) -> None:
        print(f"Dog {self.name} brings slippers")


class Cat(Animal):
    def catch_mouse(self) -> None:
        print(f"Cat {self.name} catches a mouse")


def feed_animals(animals: list) -> int:
    return sum(animal.feed() for animal in animals)
