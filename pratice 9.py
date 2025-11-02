# recursive function for factorial
def fact_recursive(n):
    if n == 1:
        return 1
    else:
        return n*fact_recursive(n-1)
print(fact_recursive(5))