# recursion = when function call itsself is called recursion
def show (number):
    if (number == 0 ): 
        return
    print(number)
    show(number-1)

show(5)   # 4 = n-1 , 3 = n-2 , 2 = n-1 , 1