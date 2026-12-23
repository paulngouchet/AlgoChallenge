# Implementation of selection sort unsing python

# Sort the list nums in place, smallest first, and return it
def selection(nums):
    for i in range(len(nums)):
        # Find the smallest value from i to the end
        min_index = i
        for j in range(i+1, len(nums)):
            if nums[j] < nums[min_index]:
                min_index = j
        # Put it at position i
        nums[i], nums[min_index] = nums[min_index], nums[i]

    return nums

# Quick check when running the file
print(selection([64, 25, 12, 22, 11]))
