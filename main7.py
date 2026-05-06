class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity  

class Bus(Vehicle):
    def __init__(self, capacity, fare_per_person):
        super().__init__(capacity)  
        self.fare_per_person = fare_per_person
    
    def total_fare(self):
        total = self.capacity * self.fare_per_person
        return total


bus1 = Bus(100,40)  

print("Capacity:", bus1.capacity)
print("Fare per person:", bus1.fare_per_person)
print("Total Fare:", bus1.total_fare())