class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def result(self):
        return 'Pass' if self.average() >= 40 else 'Fail'

if __name__ == '__main__':
    for _ in range(int(input())):
        parts = input().split()
        s = Student(parts[0], list(map(int, parts[1:])))
        print(s.name, format(s.average(), '.2f'), s.result())
