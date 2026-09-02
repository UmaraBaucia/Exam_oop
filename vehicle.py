print("Activity one")
class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def display_info(self): 
        print(f"Brand: {self.brand}, Year: {self.year}")

vehicle1 = Vehicle("Toyota", 2029)
vehicle2 = Vehicle("Ford", 2001)

vehicle1.display_info()
vehicle2.display_info()