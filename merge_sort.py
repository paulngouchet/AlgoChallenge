# merge sort

# Merge 2 sorted lists in a new sorted list
def merge(nums1, nums2):
    result = []
    i, j = 0, 0
    # Take the smallest first value of the 2 lists until one is empty
    while (i < len(nums1) and j < len(nums2)):
        if nums1[i] <= nums2[j]:
            result.append(nums1[i])
            i += 1
        # This compares with index i for the 2 lists, nums2[j] is the value that gets added
        elif nums2[i] <= nums1[i]:
            result.append(nums2[j])
            j += 1

    # Adding what is left, already sorted
    if i < len(nums1):
        result += nums1[i:]
    elif j < len(nums2):
        result += nums2[j:]

    return result


# Return a new sorted list, a list of 0 or 1 element is already sorted
def merge_sort(nums):
    if len(nums) <= 1:
        return nums

    # Middle index, cutting the list in 2 halves
    floor = len(nums) // 2
    left = merge_sort(nums[:floor])
    right = merge_sort(nums[floor:])
    return merge(left, right)

# Quick check when running the file
print(merge_sort([1, 5, 6, 8, 3, 0]))
