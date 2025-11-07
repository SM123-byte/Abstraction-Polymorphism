# Create BMW class

class BMW():

    # Create methods 

    def max_speed(self):

        print("BMW has a max speed of 150mph.")

    def fuel(self):

        print("BMW has premium unleaded in fuel type.")

class Ferrari():

    def max_speed(self):
        
        print("Ferrari has a max speed of 211 mph.")

    def fuel(self):

        print("Ferrari has premium gasoline in fuel type.")

# Calling classes

bmw = BMW()
ferrari = Ferrari()

# For loop for polymorphism 

for car in (bmw, ferrari):
    car.max_speed()
    car.fuel()