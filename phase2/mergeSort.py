def merge_arrays(left_array, right_array):
    merged_array = []
    i = j = 0
    while i < len(left_array) and j < len(right_array):
        if left_array[i] < right_array[j]:
            merged_array.append(left_array[i])
            i += 1
        else:
            merged_array.append(left_array[j])
            j += 1
    merged_array.extend(left_array[i:])
    merged_array.extend(right_array[j:])
    return merged_array

def merge_sort(array):
    if len(array) <= 1:
        return
    mid = len(array) // 2
    left_array = array[:mid]
    right_array = array[mid:]
    return merge_arrays(left_array, right_array)
