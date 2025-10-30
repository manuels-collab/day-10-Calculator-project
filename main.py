def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

def calculator():

    while arith_value != 0:
        decision = input("Do you wanna continue working on the previous result: \n Y for yes, N for No").upper()
        if decision == 'Y':






    calculator_buttons = {
        '+': add,
        '-': subtract,
        'x': multiply,
        '/': divide
    }

    f_number = int(input("Type in the first Number: \n"))
    math_operand = input("Type in your mathematical operator: +, -, x /")
    s_number = int(input("Type in the second number: "))



    arith_value = 0


    if math_operand == 'x':
        arith_value = (calculator_buttons['x'](f_number, s_number))
        print(arith_value)
    elif math_operand == '-':
        arith_value = (calculator_buttons['-'](f_number, s_number))
        print(arith_value)
    elif math_operand == '+':
        arith_value += (calculator_buttons['+'](f_number, s_number))
        print(arith_value)
    elif math_operand == '/':
        arith_value = (calculator_buttons['/'](f_number, s_number))
        print(arith_value)

