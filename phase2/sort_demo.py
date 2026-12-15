import sys
from selectionSort import selection_sort

numbers = [int(element) for element in sys.argv[1:] ]
print('Numbers before Sorting: ', numbers)
selection_sort(numbers) # Call by Reference
print('Numbers after Sorting: ', numbers)
