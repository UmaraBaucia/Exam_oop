print ("Activity 3")
class Hero:
    def __init__(self, name, __power):
        self.name = name
        self.__power = __power

    def get_power(self):
        return self.__power


class Villan:
    def __init__(self, name, __power):
        self.name = name
        self.__power = __power

    def get_power(self):
        return self.__power


class Warrior(Hero):
    def show_details(self):
        print(f"Warrior name: {self.name}")
        print(f"Warrior power: {self.get_power()}")


class Monster(Villan):
    def show_details(self):
        print(f"Monster name: {self.name}")
        print(f"Monster power: {self.get_power()}")


hero_name = input("Enter the hero's name: ")
hero_power = input("Enter the hero's power: ")
villan_name = input("Enter the villan's name: ")
villan_power = input("Enter the villan's power: ")

hero = Warrior(hero_name, hero_power)
villan = Monster(villan_name, villan_power)

print("\nCharacter details:")
hero.show_details()
villan.show_details()


