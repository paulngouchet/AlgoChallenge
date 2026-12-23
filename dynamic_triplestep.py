# Count the ways to climb n stairs with steps of 1, 2 or 3, saving the results already computed
# Faster version of triple_step.py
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

# Return the number of ways for n stairs, way_table maps n -> number of ways and gets filled on the way
# way_table must already have 1, 2 and 3, and n must be 1 or more or it recurses forever
def ways(n, way_table):
    if n in way_table:
        return way_table[n]
    
    # The last step was 1, 2 or 3 stairs, so adding the ways of the 3 previous sizes
    way_table[n] = ways(n-1, way_table) + ways(n-2, way_table) + ways(n-3, way_table)
    return way_table[n]

# Base cases
way_table = {1:1, 2:2, 3:4}
print(ways(5, way_table))
