# write a recursive function to print all element in list
def print_list(list , index=0):
    if (index == len(list)):
        return
    print(list[index])
    print_list(list, index+1)
fruits = ["apple", "banana", "cherry"]
print_list(fruits)
