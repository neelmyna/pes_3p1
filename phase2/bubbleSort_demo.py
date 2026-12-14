import sys
import bubbleSort

numbers = [int(element) for element in sys.argv[1:] ]
print('Numbers before Sorting: ', numbers)
bubbleSort.bubble_sort(numbers) # Call by Reference
print('Numbers after Sorting: ', numbers)
