# LeetCode-Python

Solving Some LeetCode problems using Python, with a few of HackerRank and of Cracking the Coding Interview. The notes at the top of a file explain how I found the solution.

| File | Problem |
|---|---|
| `addtwonnumbers.py` | add two numbers written as linked lists, units first |
| `bubble_sort.py`, `insertion_sort.py`, `selection_sort.py` | the 3 simple sorts |
| `merge_sort.py`, `merge.py` | merge sort, 2 versions |
| `duplicate.py` | remove the duplicates of a sorted list |
| `maxDepth.py` | depth of a binary tree, method to paste in LeetCode |
| `reverse.py` | reverse the digits of an integer of 32 bits |
| `recursive_digit_sum.py`, `extended_recursive_digit_sum.py` | super digit of HackerRank, the second one has the main part of the site |
| `triple_step.py` | ways to climb n stairs with steps of 1, 2 or 3 |
| `dynamic_triplestep.py` | the same with a table, so it stays fast |
| `fib_memoization.py` | Fibonacci with a table |
| `triplestep_notes.txt` | first notes on the stairs, not a program |
| `tests/` | tests of all the files |

## Run
Python 3, no library to install.
```
python3 merge_sort.py
python3 -m unittest discover tests
```
`extended_recursive_digit_sum.py` reads its input and writes in the file `OUTPUT_PATH`, like on HackerRank:
```
echo "148 3" | OUTPUT_PATH=out.txt python3 extended_recursive_digit_sum.py
```

## State
Exercises of 2019, finished.
