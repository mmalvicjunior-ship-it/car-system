class car():
    def __init__(self, color, drive, speed, brand):
        self.color = color
        self.drive = drive
        self.speed = speed
        self.brand = brand
        self.direction = "straight"
        self.x = 0
        self.y = 0  

    def get_color(self):
        return self.color

    def get_drive(self):
        print(f"{self.drive} drive is selected. Where would you like to go?")
        return self.drive

    def get_speed(self):
        return self.speed

    def get_brand(self):
        return self.brand

    def car_info(self):
        return f"{self.color} {self.brand} at position ({self.x}, {self.y}) going {self.direction} at {self.speed} km/h"
         
    def move(self):
        if self.direction == "right":
            self.x += 1
        elif self.direction == "left":
            self.x -= 1
        elif self.direction == "straight":
            self.y += 1

    def turn_right(self):
        self.direction = "right"
        print(f"{self.brand} is now turning right")


class auto_car(car):
    def accelerate(self, increase):
        self.speed += increase
        print(f"The {self.brand} accelerates to {self.speed} km/h.")

    def brake(self, decrease):
        self.speed -= decrease
        if self.speed < 0:
            self.speed = 0
        print(f"The {self.brand} slows down to {self.speed} km/h.")

    def auto_shift(self):
        if self.speed < 30:
            gear = 1
        elif self.speed < 70:
            gear = 2
        elif self.speed < 120:
            gear = 3
        else:
            gear = 4
        print(f"{self.brand} is in gear {gear}")

    def horn(self):
        print(f"{self.brand} says: Beep beep!")

my_car = auto_car("red", "AWD", 20, "Toyota")

my_car.get_drive()
my_car.turn_right()
my_car.move()
my_car.accelerate(30)
my_car.auto_shift()
print(my_car.car_info())