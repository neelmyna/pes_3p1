import sys
import linked_list

def linked_list_operations(choice, list_obj):
    match choice:
        case 1 : list_obj.insert_node()
        case 2 : list_obj.delete_node()
        case 3 : list_obj.list_nodes()
        case 4 : list_obj.search_node()
        case 5 : sys.exit('End of Program')
        case _ : print('Invalid choice entered')

def start_app(list_obj):
    while True:
        print('1:Insert 2:Delete 3:ListCandidates 4:SearchCandidate 5:Exit')
        choice = int(input('Enter your choice: '))
        linked_list_operations(choice, list_obj)

list_obj = linked_list.LinkedList()
start_app(list_obj)