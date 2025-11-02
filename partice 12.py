# function to calculate sum of list element
def list_sum(numbers):
    total = 0
    for num in numbers:
     total += num
    return total
print(list_sum([10,20,30]))