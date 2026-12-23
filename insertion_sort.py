# Insertion sort

# Sort the list nums in place, smallest first, and return it
def insertion(nums):
    # Everything on the left of i is already sorted
    for i in range(1, len(nums)):
        unsorted_element = nums[i]
        j = i
        # Shift the bigger values one place to the right to make room
        while (j > 0 and nums[j-1] > unsorted_element):
            # If the loop exit then that means that nums[j-1] < unsorted_element so we can stop
            nums[j] = nums[j-1]
            j = j - 1

        # j is now the right place for the element
        nums[j] = unsorted_element
    return nums

# Quick check when running the file
print(insertion([64, 25, 12, 22, 11]))
