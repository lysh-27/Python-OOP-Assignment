# ================================
# Activity 1: Design Your Own Class
# ================================

# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Child Class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery
    
    def make_call(self, number):
        return f"Calling {number} using {self.device_info()} 📞"
    
    def charge(self):
        return f"{self.device_info()} is charging 🔋"


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S24", "256GB", "5000mAh")
phone2 = Smartphone("Apple", "iPhone 15", "128GB", "4000mAh")

print(phone1.make_call("0712345678"))
print(phone2.charge())


# ================================
# Activity 2: Polymorphism Challenge
# ================================

class Vehicle:
    def move(self):
        pass  # method to be overridden

class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing ⛵"


# Test polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
