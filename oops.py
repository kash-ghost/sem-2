class BCA:
    class_name="bca"
    def __init__(self , name , roll_number):
        self.n=name
        self.r=roll_number
    def show(self):
        print(f'name :{self.n},roll no.:{self.r}')

stud1=BCA('hiral',1)
stud1.show()
stud2=BCA('vishu',2)
stud2.show()
stud3=BCA('faizi',3)
stud3.show()