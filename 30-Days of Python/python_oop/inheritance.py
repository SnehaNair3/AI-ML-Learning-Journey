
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

dev_1=Developer('Bobby','schacher',30000)
dev_2=Developer('Jacob','Kurian',90000)

print(dev_1.email)
print(dev_2.email)

# print(help(Developer))

print(dev_1.pay)
print(dev_1.apply_raise())
print(dev_1.pay)

