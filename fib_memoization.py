# Example of dynamic programming

# Return the n-th fibonacci number, n starts at 1. n = 0 or less never stops
# fib_table maps n -> result and is filled during the recursion
def fibonacci(n, fib_table):
    if n == 1 or n == 2:
        return 1

    if n in fib_table:
        return fib_table[n]
    # First time we see this n, compute it and save it
    else:
        fib_table[n] = fibonacci(n-1, fib_table) + fibonacci(n-2, fib_table)

    return fib_table[n]

# Base cases
fib_table ={1:1, 2:1}
print(fibonacci(4, fib_table))
