class Calculator:
    def __init__(self, first_num, symbol, second_num):
        self.first_num = first_num
        self.symbol = symbol
        self.second_num = second_num


    def calculate(self):
        if(self.symbol == '+'):
            add = self.first_num + self.second_num
            return add
        elif(self.symbol == '-'):
            minus = self.first_num - self.second_num
            return minus
        elif(self.symbol == '/'):
            divide = self.first_num / self.second_num
            return divide
        elif(self.symbol == '*'):
            off = self.first_num * self.second_num
            return off
        elif(self.symbol == '%'):
            modulo = self.first_num % self.second_num
            return modulo

try:
    digit = int(input('number: '))
    operation = input('operation: (+ - * / %): ')
    num = int(input('number: '))
except ValueError:
    print('Invalid value')
    digit = int(input('number: '))
    operation = input('operation: (+ - * / %): ')
    num = int(input('number: '))
    

calc = Calculator(first_num = digit, symbol= operation, second_num = num)
print(calc.calculate())