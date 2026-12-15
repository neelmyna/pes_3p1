def selection_sort(array):
    for i in range(len(array)-1):
        smaller_element = array[i]
        index = i
        for j in range(i+1, len(array)):
            if array[j] < smaller_element:
                smaller_element = array[j]
                index = j
        if i != index:
            array[i], array[index] = array[index], array[i]