
from datetime import time,_Time

# Difference between Methods, Class Methods and Static Methods

# Regular Mathods in the class  automatically takes the instance as the first argument.
# How can we change it such that it automatically takes the class as the first argument ?
# To do that , we use Class Method
# To turn a regular method into a class method, add a decorator to the top called class method

class Employee:

    num_of_emp=0
    raise_amount=1.04

    
    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay
        self.email=first+last+'@company.com'

        Employee.num_of_emp+=1

    def fullname(self):
        return '{} {}'.format(self.first,self.last)

    def apply_raise(self):
        self.pay=int(self.pay * self.raise_amount)

    @classmethod
    def set_raise_amount(cls,amount):
        cls.raise_amount=amount

    @classmethod
    def from_string(cls,emp_str):
        first,last,pay=emp_str.split('-')   
        return cls(first,last,pay) #  creates a new Employee object and return it.

    # Additional constructors
    @classmethod
    def fromtimestamp(cls,t):
        # Construct a date from a POSIX timestamp (like time.time())
        y,m,d,hh,mm,ss,weekday,jday,dst=_Time.localtime(t)
        return cls(y,m,d)

    @classmethod 
    def today(cls):
        # Construct a date from time.time()
        t=_Time.time()
        return cls.fromtimestamp(t)

     # If we are not using the class or instnace  variable anywhere inside the method, then it can be a static method.
    @staticmethod
    def is_workday(day):
        if day.weekday() ==5 or day.weekday() ==6:
            return False
        return True

    
emp1=Employee('Corey','Schafer',50000)
emp2=Employee('Bob','John',60000)

print(Employee.raise_amount)
print(emp1.raise_amount)
print(emp2.raise_amount)

Employee.set_raise_amount(1.05)
print(Employee.raise_amount)
print(emp1.raise_amount)
print(emp2.raise_amount)
# all changed to new amount. Because set_raise_amount() is a class method,
# which means that we are working with class now instaed of the instance and we are setting that class variable raise_amount= amount that we passed.

# We can also run class method using instance, it will still chnage the class variable.
emp1.set_raise_amount(1.07)
print(Employee.raise_amount)
print(emp1.raise_amount)
print(emp2.raise_amount)


# Use class methods as alternative constructors.
# Means that we can use this class methods in order to provide multiple ways of creating objects.

emp_str_1='John-Doe-70000'
emp_str_2='Steve-Smith-30000'
emp_str_3='Jane-Doe-90000'

first,last,pay=emp_str_1.split('-')

new_emp_1=Employee(first,last,pay)
# new_emp1=Employee.from_string(emp_str_1)

print(new_emp_1.email)
print(new_emp_1.pay)

new_emp=Employee.from_string(emp_str_1)
print(new_emp.first , new_emp.email)
print(Employee.num_of_emp)
# This is what they mean by class methods used as alternative constructors.
# Another 1 example is the date time module , construct a date from it.


# Regular methods takes  the  instance (self) as the first argument  automatically.
# Class methods takes the class (cls) as its first argement automatically. 
# Static methods dont pass anything automatically.
# Static methods dont take either the class or the instance as the first argument.
# so we can just pass the argumets that we want to work with.
import datetime
my_date=datetime.date(2016,7,10)

print(Employee.is_workday(my_date))