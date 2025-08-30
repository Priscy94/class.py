# Assignment 1
class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin

    def introduce(self):
        print(f"I am {self.name}, born in {self.origin}, and I wield the power of {self.power}!")

    def use_power(self):
        print(f"{self.name} uses {self.power} to save the day!")


class FlyingHero(Superhero):
    def __init__(self, name, power, origin, flight_speed):
        super().__init__(name, power, origin)
        self.flight_speed = flight_speed

    def use_power(self):
        print(f"{self.name} soars through the sky at {self.flight_speed} km/h using {self.power}!")


class TechHero(Superhero):
    def __init__(self, name, power, origin, gadgets):
        super().__init__(name, power, origin)
        self.gadgets = gadgets

    def use_power(self):
        print(f"{self.name} deploys {', '.join(self.gadgets)} to outsmart villains!")


hero1 = FlyingHero("SkyBolt", "Wind Manipulation", "Cloud City", 800)
hero2 = TechHero("ByteKnight", "Cyber Intelligence", "Silicon Valley", ["Drone", "EMP Blaster", "Holo Shield"])


for hero in [hero1, hero2]:
    hero.introduce()
    hero.use_power()


# Assgnment 2
class Vehicle:
    def move(self):
        print("This vehicle moves in its own way.")


class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying through the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing across the water 🚤")

vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
