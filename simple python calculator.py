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
    equation = input('Your equation: ')
    equation_split = equation.split()
    x,  y,  z = equation_split

    x = int(x)
    z = int(z)
except ValueError:
    print('Invalid value')

calc = Calculator(first_num = x, symbol= y, second_num = z)
print(calc.calculate())