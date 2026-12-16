def firstMissingPositive(nums):
    temp_nums = sorted(nums)
    j = 1
    i = 0
    while i < len(nums):
        if temp_nums[i] > 0:
            if j != temp_nums[i]:
                return j
            else:
                j += 1
        i += 1
    return j

nums = [7, 8, 9, 10, 11, 12]
print(f'Output = {firstMissingPositive(nums)}')
