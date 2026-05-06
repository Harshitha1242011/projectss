class BMW:
    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return "250 km/h"


class Ferrari:
    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return "340 km/h"


def show_details(car):
    print("Fuel Type:", car.fuel_type())
    print("Max Speed:", car.max_speed())
    print("-" * 20)


b = BMW()
f = Ferrari()

show_details(b)
show_details(f)