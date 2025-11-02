# function returning multiple value
def cal(a,b):
    return a+b , a-b, a*b, a / b
add, sub, mul, div, = cal(10,5)
print("Addition :",add)
print("Subtraction :",sub)
print("Multiplication :",mul)
print("Division :",div)
