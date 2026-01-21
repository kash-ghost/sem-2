class car:
    wheel=4
    def __init__(self,brand_name,model_name,colour_code):
        self.brand=brand_name
        self.model=model_name
        self.colour=colour_code
object=car('BMW','m5','balck')
object1=car('bugatti','chiron','black')
object2=car('bentley','surs','black')
object3=car('rolls','phantom','black')
print(f'car brand is {object.brand} and car colour is {object.model}')
print(f'car brand is {object1.brand} and car colour is {object1.colour}')
class bike:
    wheel=2
    def __init__(self,brand_name,top_speed):
        self.bike_brand=brand_name
        self.bike_top_speed=top_speed
        pass
object=bike('kawasaki','390kmph')
object1=bike('yamaha','360kmph')
object2=bike('bmw','380kmph')
object3=bike('honda','320kmph')   
print(f'car brand is {object.bike_brand} and car colour is {object.bike_top_speed}')
print(f'car brand is {object1.bike_brand} and car colour is {object1.bike_top_speed}')
#fuction ko bolte h method 