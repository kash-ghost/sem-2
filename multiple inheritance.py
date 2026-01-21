class parent1:
    def __init__(self,f):
        self.father_name=f
        print(f"father: {self.father_name}")
class parent2:
    def __init__(self, m):
        self.mother_name=m
        print(f"mother: {self.mother_name}")
class child(parent1,parent2):
    def __init__(self, father, mother, c):
        self.name=c
        parent1.__init__(self,father)
        parent2.__init__(self,mother)
        print(f"child: {self.name}")
obj=child('alpha','beta','theta')
 