import sys
#from selectionSort import selection_sort
from mergeSort import merge_sort

numbers = [int(element) for element in sys.argv[1:] ]
print('Numbers before Sorting: ', numbers)
merge_sort(numbers) # Call by Reference
print('Numbers after Sorting: ', numbers)
