#Q1
my_list = [10, 20, 30, 40]
x = my_list[2]

for item in my_list:
    print(item)

for i in my_list:
    for j in my_list:
        print(i, j)

my_dict = {"a": 1, "b": 2, "c": 3}
value = my_dict["b"]

def binary_search(sorted_list, target):
    low, high = 0, len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid] == target:
            return mid
        elif sorted_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1