
# Every class in Python inherits from the base object class.

class Employee:

    raise_amount=1.04

    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay
        self.email=first +last+'@company.com'

    def fullname(self):
        return '{} {}'.format(self.first,self.last)    

    def apply_raise(self):
        self.pay=int(self.pay * self.raise_amount)


class Developer(Employee):
    raise_amount=1.10

    def __init__(self,first,last,pay,prog_lang):
        super().__init__(first,last,pay)
        # Employee.__init__(first,last,pay)
        self.prog_lang=prog_lang



class Manager(Employee):

    def __init__(self,first,last,pay,employees=None):
        super().__init__(first,last,pay)  
        if employees is None:
              self.employees=[]
        else:
            self.employees=employees 

    def add_emp(self,emp):
        if emp not in self.employees:
            self.employees.append(emp) 

    def remove_emp(self,emp):
        if emp in self.employees:
            self.employees.remove(emp)   

    def print_emps(self):
        for emp in self.employees:
            print('-->',emp.fullname())                         

dev_1=Developer('Bobby','schacher',30000,'Python')
dev_2=Developer('Jacob','Kurian',90000,'Java')

manager_1=Manager('Sue','Smith',90000,[dev_1])

print(manager_1.email)
manager_1.print_emps()
manager_1.add_emp(dev_2)
manager_1.print_emps()
manager_1.remove_emp(dev_1)
manager_1.print_emps()

print(dev_1.email)
print(dev_2.email)
print(dev_1.prog_lang)

# print(help(Developer))

print(dev_1.pay)
print(dev_1.apply_raise())
print(dev_1.pay)


# isinstance() - will tell us if an object is an instance of a class
print(isinstance(manager_1,Manager))
print(isinstance(manager_1,Employee))
print(isinstance(manager_1,Developer))

# issubclass() - tells us if a class is a subclass of other
print(issubclass(Developer,Employee))
print(issubclass(Manager,Employee))
print(issubclass(Manager,Developer))


# Real world example of subclassing 
# Python exceptions module in Python whiskey library


