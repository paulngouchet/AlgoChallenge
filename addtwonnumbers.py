# LeetCode "add two numbers", the digits are stored in linked lists in reverse order
# Unfinished: sum2list has no body so python can't parse this file, nothing imports it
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


# Walk the linked list l1 (nodes with .val and .next) and return its digits in a python list
def extract(l1):
    head = l1
    extracted = []
    
    # Stop at the last node, its value is added after the loop
    while head.next != None:
        extracted.append(head.val)
        head = head.next
    extracted.append(head.val)
    return extracted

# Should turn the list of digits into the integer, index 0 is the units digit
# Returns 0 for now, range(size - 1, -1) has no negative step so the loop never runs
def combine(array_list):
    size = len(array_list)
    sum = 0
    # 4
    for i in range(size - 1, -1):
        # Weight of the digit, i * 10 is not the power of ten of this position (10**i)
        step = (i * 10) * array_list[i]
        sum += step

    return sum


# Add the 2 integers and return the digits of the result, biggest digit first
# Same name as the python builtin sum, so it hides it in this file
def sum(integer1, integer2):
    final_sum = integer1 + integer2
    return [int(i) for i in str(final_sum)]

# Should turn the list of digits back into a linked list, never written
def sum2list():
