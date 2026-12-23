import os

# Complete the superDigit function below.

def summation(str_number):
    sum = 0
    for num in str_number:
        sum += int(num)
    return list(str(sum))

def summation2(str_number, size):
    sum = 0
    # Digit by digit, int() of the whole text refuses more than 4300 digits
    for i in range(size-1, -1, -1):
        sum += int(str_number[i])
    return str(sum), len(str(sum))



def recursion2(str_number, size):
    if size == 1:
        return int(str_number)
    else:
        new_number, new_size = summation2(str_number, size)
        return recursion2(new_number, new_size)

def recursion(str_number):
    if len(str_number) == 1:
        return int(str_number[0])
    else:
        new_number = summation(str_number)
        return recursion(new_number)

def superDigit2(n, k):
    first_sum, size = summation2(n, len(n))
    total = str(int(first_sum) * k)
    return recursion2(total, len(total))

def superDigit(n, k):
    # n repeated k times has k times the same sum of digits, so the big number is never built
    first_sum = int("".join(summation(n)))
    return recursion(list(str(first_sum * k)))

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    # raw_input does not exist in python 3
    nk = input().split()
    n = nk[0]
    k = int(nk[1])
    result = superDigit(n, k)
    fptr.write(str(result) + '\n')
    fptr.close()
