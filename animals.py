print("Activity 2")
class Animal:
	def __init__(self, name, sound):
		self.name = name
		self.sound = sound

	def make_sound(self):
		print(f"{self.name} makes {self.sound}")

animal1 = Animal("dog", "guau")
animal2 = Animal("cat", "miau")

animal1.make_sound()
animal2.make_sound()

class Dog(Animal):
	def __init__(self, name):
		super().__init__(name, "guau")

	def make_sound(self):
		print(f"{self.name} makes {self.sound}")


class Cat(Animal):
	def __init__(self, name):
		super().__init__(name, "miau")

	def make_sound(self):
		print(f"{self.name} makes {self.sound}")


dog = Dog("Dog")
cat = Cat("Cat")

dog.make_sound()
cat.make_sound()
