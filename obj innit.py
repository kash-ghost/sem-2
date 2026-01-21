class car:
    def __init__(me,brand_name,model_name,colour_code):
        me.brand=brand_name
        me.model=model_name
        me.colour=colour_code
object=car('BMW','m5','balck')
object1=car('bugatti','chiron','black')
#print(f'car brand is {object.brand} and car colour is {object.model}')
#print(f'car brand is {object1.brand} and car colour is {object1.colour}')
class math:
    a=10
    b=20
    def sum(self):
        print(self.a+self.b)
    def subtract(self):
        print(self.a-self.b)
object=math()
object.sum()
object.subtract()
#class k andar sum or substraction krna.
#class k bahar access krne k liye obj.---
#class k andar variable ko access krne k liye self.---- use krna h 
#__ lagane s data private ho jata h 
#private data ko sirf class k andar access kr sakte h





