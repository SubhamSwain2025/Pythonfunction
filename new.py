
cities = [ "delhi", "odisha","cuttack"]
heroes = ["thor" , "saktiman "]

def print_len(cities):
    print(len(cities))
# print_len(cities)
# print_len(heroes)

def print_list(cities):
    for item in cities:
        print(item, end =" ")

print_list(cities)