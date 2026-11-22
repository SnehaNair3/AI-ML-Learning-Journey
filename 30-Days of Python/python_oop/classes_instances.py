
# Method - a function associated with a class.
# Class - is basically a blueprint for creating instances.

# Instance variables and class variables ?
# INSTANCE VARIABLES - contain data that is unique to each instance



class Employee:
    pass

# Instances for class Employee
emp1=Employee()
emp2=Employee()
print(emp1)
print(emp2)

# Instance variables
emp1.first='Corey'
emp1.last='Schafer'
emp1.email='CoreySchafer@gmail.com'
emp1.pay=50000

emp2.first='Tesr'
emp2.last='User'
emp2.email='TestUser@gmail.com'
emp2.pay=60000

print(emp1.email)
print(emp2.email)

# Create this automatically when an employee is created rather than manually.
# For that, we create a special method called init method.
# self - Think of it as the constructor - when we create methods within a class, they receive the instance as the first argument automatically.

# Each method within a class automatically takes the instance as the first argument, so we are gonna call self (instance) 


class Employee:

    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay
        self.email=first+last+'@gmail.com'

    def fullname(self):
            return '{} {}'.format(self.first, self.last)

emp_1=Employee('Corey','Schafer',50000)   
# emp_1 will be passed in as self and then it will set all of the attributes to  the mentioned values.  
emp_2=Employee('Bob','John',90000)  

print(emp_1)
print(emp_2)

print(emp_1.first , emp_1.email)
print(emp_2.first , emp_2.email)

print('{} {}'.format(emp_1.first, emp_1.last))
print(emp_1.fullname())
print(emp_2.fullname())
print(Employee.fullname(emp_1))
print(Employee.fullname(emp_2))
# When we call the method on the class, we need to pass in the instance that we want to run the method with, so we need to pass in the instance.
# When we call the method with instance, we dont need to pass in the self (instance), it does it automatically.


# Class variables are variables that are shared among all the instances of a class.
# While instance variables are unique for each instance like name, email and pay.
# Class variables are the same for each instance.
class Employee:

     def __init__(self,first,last,pay):
          self.first=first
          self.last=last
          self.pay=pay
          self.email=first+last+"@company.com"

     def fullname(self):
         return '{} {}'.format(self.first,self.last)     

     def apply_raise(self):
          self.pay=int(self.pay * 1.04) 


emp1=Employee('Corey','Schafer',50000)
emp2=Employee('Bob','Philip',50000)

print(emp1.pay)
emp1.apply_raise()
print(emp1.pay)


class Employee1:
     
     num_of_emp=0 # Increment it everytime a new emp is created.
     # We can do it inside init() methid since the init() method runs everytime we create a new employee.
     raise_amount=1.04

     def __init__(self,first,last,pay):
          self.first=first
          self.last=last
          self.pay=pay
          self.email=first+last+'@company.com'

          Employee1.num_of_emp +=1 # we used class name because we dont have a need to this variable to be overridden so that its different for each instance. Its the same for all.

     def fullname(self):
          return '{} {}'.format(self.first,self.last)

     def apply_raise(self):
          self.pay=int(self.pay * Employee1.raise_amount)  # self.raise_amount ✅

     def apply_raise1(self):
          self.pay=int(self.pay * self.raise_amount)     
emp11=Employee1('Corey','Schafer',50000)              
emp12=Employee1('Alice','Emerald',70000)   

print(emp11.pay)
emp11.apply_raise()
print(emp11.pay)
print(emp12.pay)
emp12.apply_raise()
print(emp12.pay)
# Class variables can also be accessed from the instance.

print(Employee1.raise_amount)
print(emp11.raise_amount)
print(emp12.raise_amount)
# So  class variables can be accessed from class as well as from both the instances.

print(emp11.__dict__) # namespace for emp11 , no raise-amount here.
print(Employee1.__dict__)  # raise_amount displayed here.
print(emp12.__dict__)

Employee1.raise_amount=1.05 # chnages the raise_amount for the class and all of the instances.
print(Employee1.raise_amount)
print(emp11.raise_amount)
print(emp12.raise_amount)

# Set the raise_amount using instance instaed of the class
emp11.raise_amount= 0.05
print(Employee1.raise_amount)
print(emp11.raise_amount)
print(emp12.raise_amount)
# only changes the raise_amount for that particular instance.
print(emp11.__dict__) # Now emp11 has raise_amount within its namespace.
# It finds the raise_amount within its own namespace and returns that value before going and searching the class .
# We didnt set teh raise_amount on emp12, so it still falls back to the class's value.

print(emp12.pay)
emp12.apply_raise1()
print(emp12.pay)

print(emp11.pay)
emp11.apply_raise()
print(emp11.pay)

print(emp12.raise_amount)
print(emp11.raise_amount)

print(Employee1.num_of_emp)