'''Input: (2 -> 4 -> 3) + (5 -> 6 -> 4)
Output: 7 -> 0 -> 8
Explanation: 342 + 465 = 807.
size 3 means 100
number * 10
2 4 3
5 6 4
to go steps by steps
1st function - takes as input the linked list and returns an array with the number
extracted from the list
2nd function takes as input the array and return the integer
3rd function takes as input 2 integers, calculate the sum 807, produces array which will loop through in reverse order
4th function takes as input an array and returns a linked list
main function combines everything '''


def extract(l1):
    head = l1
    extracted = []
    
    while head.next != None:
        extracted.append(head.val)
        head = head.next
    extracted.append(head.val)
    return extracted

def combine(array_list):
    size = len(array_list)
    total = 0
    # Going from the biggest digit to the units, the step -1 was missing so the loop never ran
    for i in range(size - 1, -1, -1):
        # The digit at index i is worth 10**i, not i * 10
        step = (10 ** i) * array_list[i]
        total += step

    return total


# Renamed from sum, it was hiding the python builtin
def sum_digits(integer1, integer2):
    final_sum = integer1 + integer2
    return [int(i) for i in str(final_sum)]

# Same node as LeetCode
class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

# 4th function of the plan above, sum_digits gives the biggest digit first
# so adding each one in front leaves the units at the head
def sum2list(digits):
    head = None
    for digit in digits:
        head = ListNode(digit, head)
    return head

def add_two_numbers(l1, l2):
    return sum2list(sum_digits(combine(extract(l1)), combine(extract(l2))))
