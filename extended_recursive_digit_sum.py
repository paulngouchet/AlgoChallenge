# HackerRank "recursive digit sum": repeat the number n k times, then sum the digits until one digit is left
# Has 2 versions, superDigit works on a list of digits and superDigit2 works on an integer
# Only superDigit is called at the bottom. The main part is python 2 (raw_input)
import math
import os
import random
import re
import sys
import copy

# Complete the superDigit function below.

# Return the digits of the string n repeated k times, as a list of characters
def generate(n,k):
    str_number = list(n)
    # Copy of the first digits, needed because str_number grows in the loop
    initial = copy.deepcopy(str_number)
    for i in range(k - 1):
        str_number.extend(initial)
    #print(str_number)
    return str_number

# Same as generate but keeps a string, returns the string and its length
def generate2(n,k):
    str_number = n
    for i in range(k - 1):
        str_number += n
    return str_number, len(str_number)

# Sum the digits and return the result as a list of characters, ready for the next turn
def summation(str_number):
    sum = 0
    for num in str_number:
        sum += int(num)
    return list(str(sum))

# Sum the digits with divisions by powers of 10 instead of reading characters
# Returns the sum as a string and its length. The / needs to be // in python 3
def summation2(str_number, size):
    # Digits printed below are only debug output
    number = int(str_number)
    print(number)
    print(size)
    sum = 0
    # From the biggest digit to the units
    for i in range(size-1, -1, -1):
        digit = number / (10**i)
        sum += digit
        # Remove the digit just counted
        number -= digit*(10**i)
    return str(sum), len(str(sum))



# Keep summing with summation2 until size is 1, returns the last digit as an integer
def recursion2(str_number, size):
    if size == 1:
        return int(str_number)
    else:
        new_number, new_size = summation2(str_number, size)
        return recursion2(new_number, new_size)

# Keep summing with summation until one digit is left, returns it as an integer
def recursion(str_number):
    if len(str_number) == 1:
        return int(str_number[0])
    else:
        new_number = summation(str_number)
        return recursion(new_number)

# Integer version, n is a string of digits and k the number of repeats
def superDigit2(n, k):
    str_number, size = generate2(n,k)
    if size == 1:
        return int(str_number)

    return recursion2(str_number, size)

# List version, n is a string of digits and k the number of repeats
def superDigit(n, k):
    str_number = generate(n,k)

    # Already one digit. int() on a list fails here, recursive_digit_sum.py uses str_number[0]
    if len(str_number) == 1:
        return int(str_number)

    return recursion(str_number)

# HackerRank gives the output file in OUTPUT_PATH and sends "n k" on the standard input
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    nk = raw_input().split()
    n = nk[0]
    k = int(nk[1])
    result = superDigit(n, k)
    fptr.write(str(result) + '\n')
    fptr.close()
