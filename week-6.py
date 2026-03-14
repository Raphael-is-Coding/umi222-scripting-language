class Calculator:
    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2
        self.memory = []

    def sum(self):
        result = self.num1 + self.num2
        self.memory.append(result)
        print(result)

    def multiple(self):
        result = self.num1 * self.num2
        self.memory.append(result)
        print(result)



A = Calculator(4,5)
A.sum()
A.multiple()


class multipletable :
    def __init__(self,num):
        self.num = num

    def table(self):
        b = 1
        for i in range(10):
            result = self.num * b
            print(f"{self.num} x {b} = {result}")
            b = b + 1


A = multipletable(5)
A.table()