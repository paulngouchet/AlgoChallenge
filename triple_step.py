# Count the ways to climb n stairs with steps of 1, 2 or 3, simple recursion
# Slow for big n, dynamic_triplestep.py saves the results
'''ways(1) -> 1
ways(2) -> 1 1,  2
ways(3) - 1 1 1 , 1 2 , 2 1, 3
ways(4) - 1 1 1 1 , 1 2 1 ,  1 1 2 , 2 1 1, 2 2,  1 3,  3 1
I would say that the formula will look in the following way:
K(1) = 1
K(2) = 2
k(3) = 4
K(n) = K(n-3) + K(n-2) + K(n - 1)
'''

# Return the number of ways for n stairs, n must be 1 or more or it recurses forever
def ways(n):
    if n == 1 :
        return 1
    if n == 2:
        return 2
    if n == 3:
        return 4

    # The last step was 1, 2 or 3 stairs
    number_ways = ways(n-1) + ways(n-2) + ways(n-3)
    return number_ways

print(ways(5))
