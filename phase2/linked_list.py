from node import Node
from candidate import Candidate

class LinkedList:
    def __init__(self):
        self.first = None
        print('Empty List is created')

    def insert_node(self):
        name = input('Enter candidate name: ')
        qualification = input('Enter candidate qualification: ')
        technology = input('Enter candidate technology: ')
        year_of_passout = int(input('Enter candidate year of pass out: '))

        newCandidate = Candidate(name, qualification, year_of_passout, technology)

        newNode = Node(newCandidate)

        if self.first is None: # if linked list is empty
            self.first = newNode # make the new node as the 1st node of the linked list
            return
        temp = self.first
        while temp.link is not None: # until last node is not found/reached
            temp = temp.link # traverse to the next node
        temp.link = newNode # attach the new node to the existing last node

    def delete_node(self):
        if self.first is None: # check if list is empty
            print('No candidates found to delete')
            return
        if self.first.link is None: # check if the linked has only one node
            print('Deleted Candidate is', self.first.candidate)
            self.first = None
            return
        temp = self.first
        while temp.link.link is not None:
            temp = temp.link
        print('Deleted Candidate is', temp.link.candidate)
        temp.link = None # Make the last but node as the last node

    def search_node(self):
        if self.first is None: # check if list is empty
            print('No candidates present in the list')
            return
        temp = self.first
        search_candidate = input('Enter name of the candidate to search: ')
        while temp is not None:
            if temp.candidate.name == search_candidate:
                print(temp.candidate)
                return
            temp = temp.link
        print(f'Candidate with name {search_candidate} not found')

    def list_nodes(self):
        if self.first is None: # check if list is empty
            print('No candidates present in the list')
            return
        temp = self.first
        while temp is not None: # go till end of the list
            print(temp.candidate)
            temp = temp.link # traverse to the next node
