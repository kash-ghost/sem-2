class vehicle:
    def show(self):
        print("every vehicle has an engine")
class car (vehicle):
    def display(self):
        print("vehicle: has 4 wheels")
obj=car()
obj.show()
