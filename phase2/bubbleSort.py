def bubble_sort(array):
	swap_count = 0
	condition_count = 0
	for i in range(0, len(array)-1):
		sorted = True
		for j in range(0, len(array)-1-i):
			condition_count += 1
			if array[j] > array[j+1]:
				array[j], array[j+1] = array[j+1], array[j]
				swap_count += 1
				sorted = False
		print(array)
		if sorted:
			break
	print(f'Swap Count = {swap_count}')
	print(f'Condition Count = {condition_count}')