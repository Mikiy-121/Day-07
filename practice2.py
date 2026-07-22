#Q2
import time

account_numbers = [f"ACC{i}" for i in range(100_000)]
account_list = account_numbers
account_dict = {acc: True for acc in account_numbers}
target = "ACC99999"

start = time.perf_counter()
found_in_list = target in account_list
end = time.perf_counter()
list_time = end - start


start = time.perf_counter()
found_in_dict = target in account_dict
end = time.perf_counter()
dict_time = end - start

print(f"List search time: {list_time:.6f} seconds")
print(f"Dict search time: {dict_time:.6f} seconds")
print(f"List is {list_time / dict_time:.0f}x slower than dict")