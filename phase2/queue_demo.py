import sys
import queue

def queue_operations(choice, queue_obj):
    match choice:
        case 1 : queue_obj.en_queue()
        case 2 : queue_obj.de_queue()
        case 3 : queue_obj.list_elements()
        case 4 : queue_obj.first_element()
        case 5 : sys.exit('End of Program')
        case _ : print('Invalid choice entered')

def start_app(queue_obj):
    count_of_operations = 10
    while count_of_operations >= 1:
        print('1:Insert 2:Delete 3:ListElements 4:FirstElement 5:Exit')
        choice = int(input('Enter your choice: '))
        queue_operations(choice, queue_obj)
        count_of_operations -= 1

queue_obj = queue.Queue(6)
start_app(queue_obj)