import sys
import stack as Stk
import os

def stack_operations(choice, stack_obj):
    match choice:
        case 1 : stack_obj.push()
        case 2 : stack_obj.pop()
        case 3 : stack_obj.list_elements()
        case 4 : stack_obj.top_element()
        case 5 : sys.exit('End of Program')
        case _ : print('Invalid choice entered')

def start_app(stack_obj):
    count_of_operations = 20
    while count_of_operations >= 1:
        print('1:Push 2:Pop 3:ListElements 4:TopElement 5:Exit')
        choice = int(input('Enter your choice: '))
        stack_operations(choice, stack_obj)
        count_of_operations += 1

stack_obj = Stk.Stack(5)
start_app(stack_obj)