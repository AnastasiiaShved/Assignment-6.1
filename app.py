import sys


def add(n1, n2):
    return n1 + n2


def sub(n1, n2):
    return n1 - n2


def mul(n1, n2):
    return n1 * n2


def div(n1, n2):
    return n1 / n2

n1 = int(sys.argv[1])   
op = sys.argv[2]        
n2 = int(sys.argv[3])   

if op == "add":
    print(f"{n1} + {n2} = {add(n1, n2)}")
elif op == "sub":
    print(f"{n1} - {n2} = {sub(n1, n2)}")
elif op == "mul":
    print(f"{n1} * {n2} = {mul(n1, n2)}")
elif op == "div":
    print(f"{n1} / {n2} = {div(n1, n2)}")
else:
    print("Invalid operation. Use 'add' or 'sub' or 'mul' or 'div'.")
