# create class
class Vehicle:

    # create init method
    def __init__(self, max_speed, mileage):

        # bind the arguments
        self.max_speed = max_speed
        self.mileage = mileage

# object creation
mode1X = Vehicle(240, 18)

# access var in init method
print("Model max Speed:",mode1X.max_speed)
print("Model Mileage:", mode1X.mileage)