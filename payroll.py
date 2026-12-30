from abc import ABC, abstractmethod

class Employee(ABC):
    count = 0

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary
        Employee.count += 1

    @property
    def salary(self):
        return self.__salary

    @abstractmethod
    def bonus(self):
        pass

    @classmethod
    def total_employees(cls):
        return Employee.count

    def __str__(self):
        return f'{self.name}: {self.salary + self.bonus()}'

    def __gt__(self, other):
        return self.salary + self.bonus() > other.salary + other.bonus()

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def bonus(self):
        return 1000 * self.team_size

class Developer(Employee):
    def bonus(self):
        return self.salary // 10

if __name__ == '__main__':
    check = input().strip()
    staff = []
    for _ in range(int(input())):
        kind, name, salary, *extra = input().split()
        if kind == 'Manager':
            staff.append(Manager(name, int(salary), int(extra[0])))
        else:
            staff.append(Developer(name, int(salary)))
    if check == 'objects':
        for person in staff:
            print(person.name, person.salary)
    elif check == 'encapsulation':
        for person in staff:
            try:
                person.salary = 0
                print('Not protected')
            except AttributeError:
                private = hasattr(person, '_Employee__salary')
                print('Protected' if private else 'Not private')
    elif check == 'abstraction':
        try:
            Employee('Test', 1)
            print('Employee is not abstract')
        except TypeError:
            print('Employee is abstract')
    elif check == 'inheritance':
        for person in staff:
            print(person.name, isinstance(person, Employee), hasattr(person, 'team_size'))
    elif check == 'polymorphism':
        for person in staff:
            print(person.name, person.bonus())
    elif check == 'classmethod':
        print('Employees:', Employee.total_employees())
    elif check == 'operators':
        best = staff[0]
        for person in staff:
            print(person)
            if person > best:
                best = person
        print('Highest paid:', best.name)
