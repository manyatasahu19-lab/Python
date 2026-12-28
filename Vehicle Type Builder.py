class Vehicle:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
    def show_details(self):
        print("Brand:", self.brand)
        print("Color:", self.color)
class Car(Vehicle):
    def __init__(self, brand, color, model, seats):
        self.model = model
        self.seats = seats
        super().__init__(brand, color)
    def show_details(self):
        print("Model:", self.model)
        print("Seats:", self.seats)
        super().show_details()
    def vehicle_type(self):
        print(self.brand, "is a car")
my_car = Car("BMW","Black","BMW X7","6")
my_car.show_details()
my_car.vehicle_type()
print("Is Car a subclass of Vehicle?", issubclass(Car, Vehicle))