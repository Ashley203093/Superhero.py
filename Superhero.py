# Class Definitions
class Superhero:
    def __init__(self, name, power, strength):
        self.name = name
        self.power = power
        self.__strength = strength

    def show_hero(self):
        print(f"{self.name} uses {self.power}!")

    def get_strength(self):
        return self.__strength

    def set_strength(self, value):
        if value >= 0:
            self.__strength = value
        else:
            print("Strength must be non-negative!")

class FlyingHero(Superhero):
    def __init__(self, name, power, strength, flight_speed):
        super().__init__(name, power, strength)
        self.flight_speed = flight_speed

    def show_hero(self):
        print(f"{self.name} flies with {self.power} at {self.flight_speed} km/h!")

# Example Usage
if __name__ == "__main__":
    hero1 = Superhero("Storm", "Weather Control", 80)
    hero1.show_hero()

    hero2 = FlyingHero("Falcon", "Wing Suit", 65, 300)
    hero2.show_hero()

    print("Hero1 Strength:", hero1.get_strength())
    hero1.set_strength(90)
    print("Updated Strength:", hero1.get_strength())
