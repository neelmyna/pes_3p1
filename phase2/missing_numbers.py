'''
Read M
Read M numbers ORIGINAL_LIST
Read N
Read M numbers TRANSPORTED_LIST
Sort both the lists
Compare linearly (O(n))
Add missing numbers to MISSING_NUMBERS
Print set(MISSING_NUMBERS)
'''
import sys

def find_mssing_elements(original_list, transported_list):
    missing_numbers = []
    i = 0
    for j in range(len(transported_list)):
        if original_list[i] != transported_list[j]:
            missing_numbers.append(original_list[i])
        else:
            j += 1
        if j == len(transported_list):
            break
    if i < len(original_list):
        missing_numbers.extend

m = int(sys.argv[1])
n = int(sys.argv[2])

original_list = []
transported_list = list()

print(f'Enter {m} numbers being transported')
for i in range(m):
    element = int(input())
    original_list.append(element)

print(f'Enter {n} numbers that are transported')
for i in range(n):
    element = int(input())
    transported_list.append(element)

original_list.sort()
transported_list.sort()

print(f'Original List is: {original_list}')
print(f'Transported List is: {transported_list}')

missing_numbers = find_mssing_elements(original_list, transported_list)

'''
ol = [11, 12, 12, 12, 15, 20, 24, 25 25, 30, 40, 40, 50]
ts = [12, 15, 24, 25, 25, 30, 40]
ml = [11, 12, 12, 20, 40, 50]
O/P {11, 12, 20, 40, 50}
'''