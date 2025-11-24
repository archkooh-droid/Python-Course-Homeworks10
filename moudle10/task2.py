class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.distance_traveled = 0

    def accelerate(self, speed_change):
        self.current_speed += speed_change
        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed
        if self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        distance = self.current_speed * hours
        self.distance_traveled += distance


class ElectricCar(Car):
    def __init__(self, registration_number, max_speed, battery_capacity):
        super().__init__(registration_number, max_speed)
        self.battery_capacity = battery_capacity  # in kWh

    def print_info(self):
        print(f"Electric Car: {self.registration_number}")
        print(f"Max Speed: {self.max_speed} km/h")
        print(f"Battery Capacity: {self.battery_capacity} kWh")
        print(f"Distance Traveled: {self.distance_traveled} km")
        print("-" * 30)


class GasolineCar(Car):
    def __init__(self, registration_number, max_speed, tank_volume):
        super().__init__(registration_number, max_speed)
        self.tank_volume = tank_volume  # in liters

    def print_info(self):
        print(f"Gasoline Car: {self.registration_number}")
        print(f"Max Speed: {self.max_speed} km/h")
        print(f"Tank Volume: {self.tank_volume} liters")
        print(f"Distance Traveled: {self.distance_traveled} km")
        print("-" * 30)


# Main program
if __name__ == "__main__":
    # Create cars
    electric_car = ElectricCar("ABC-15", 180, 52.5)
    gasoline_car = GasolineCar("ACD-123", 165, 32.3)

    # Set speeds
    electric_car.accelerate(120)  # Electric car speed: 120 km/h
    gasoline_car.accelerate(110)  # Gasoline car speed: 110 km/h

    # Drive for 3 hours
    electric_car.drive(3)
    gasoline_car.drive(3)

    # Print results
    print("Car Information After 3 Hours Drive:")
    print("=" * 40)
    electric_car.print_info()
    gasoline_car.print_info()