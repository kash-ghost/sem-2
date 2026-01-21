class employee_info:
    class_name="employee"
    def __init__(self , employee_id , employee_post , employee_salary):
        self.id=employee_id
        self.post=employee_post
        self.salary=employee_salary
    def show(self):
        print(f'employee id :{self.id}, employee post :{self.post} and salary is {self.salary}')

employee1=employee_info(123,'manager',10000)
employee1.show()
employee2=employee_info(456,'id sweeper',8000)
employee2.show()
employee3=BCA()
employee3.show()