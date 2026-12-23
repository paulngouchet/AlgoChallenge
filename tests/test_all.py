# python3 -m unittest discover tests
import itertools
import os
import subprocess
import sys
import tempfile
import unittest

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, root)
import addtwonnumbers, bubble_sort, duplicate, dynamic_triplestep, extended_recursive_digit_sum as extended, fib_memoization
import insertion_sort, maxDepth, merge, merge_sort, recursive_digit_sum, reverse, selection_sort, triple_step


class Same:
    # Equal values, but we can see which one was first
    def __init__(self, name): self.name = name
    def __le__(self, other): return True
    def __lt__(self, other): return False


class Tests(unittest.TestCase):
    def test_sorts(self):
        for size in range(6):
            for values in itertools.product(range(4), repeat=size):
                for sort in (bubble_sort.bubble_sort, insertion_sort.insertion, selection_sort.selection, merge.merge_sort, merge_sort.merge_sort):
                    self.assertEqual(sort(list(values)), sorted(values))

    def test_merge_is_stable(self):
        for module in (merge, merge_sort):
            self.assertEqual([v.name for v in module.merge([Same('a')], [Same('b')])], ['a', 'b'])

    def test_super_digit(self):
        for function in (extended.superDigit, extended.superDigit2, recursive_digit_sum.superDigit):
            for n in ('0', '1', '9', '10', '148', '9875'):
                for k in (1, 3, 4):
                    self.assertEqual(function(n, k), 0 if n == '0' else (int(n * k) - 1) % 9 + 1)
            # Biggest case of HackerRank
            self.assertEqual(function('7' * 100000, 100000), (7 * 100000 * 100000 - 1) % 9 + 1)

    def test_hackerrank_main(self):
        with tempfile.TemporaryDirectory() as folder:
            out = os.path.join(folder, 'out')
            subprocess.run([sys.executable, os.path.join(root, 'extended_recursive_digit_sum.py')], input=b'148 3\n', env={**os.environ, 'OUTPUT_PATH': out}, check=True)
            self.assertEqual(open(out).read(), '3\n')

    def test_add_two_numbers(self):
        for a, b in ((342, 465), (0, 0), (999, 1), (5, 12345)):
            node = addtwonnumbers.add_two_numbers(*(addtwonnumbers.sum2list([int(c) for c in str(n)]) for n in (a, b)))
            self.assertEqual(int(''.join(map(str, reversed(addtwonnumbers.extract(node))))), a + b)

    def test_steps_and_fibonacci(self):
        self.assertEqual([triple_step.ways(n) for n in range(1, 8)], [1, 2, 4, 7, 13, 24, 44])
        self.assertEqual(dynamic_triplestep.ways(20, {1: 1, 2: 2, 3: 4}), triple_step.ways(20))
        self.assertEqual(fib_memoization.fibonacci(50, {}), 12586269025)
        for call in (lambda: triple_step.ways(0), lambda: dynamic_triplestep.ways(0, {}), lambda: fib_memoization.fibonacci(0, {})):
            self.assertRaises(ValueError, call)

    def test_reverse_duplicate_depth(self):
        self.assertEqual([reverse.reverse(n) for n in (123, -123, 120, 0, 1534236469, -2**31)], [321, -321, 21, 0, 0, 0])
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        self.assertEqual((duplicate.duplicate(nums), nums), (5, [0, 1, 2, 3, 4]))
        node = lambda left=None, right=None: type('Node', (), {'left': left, 'right': right})()
        solution = type('Solution', (), {'maxDepth': maxDepth.maxDepth})()
        self.assertEqual(solution.maxDepth(node(node(), node(node(), node()))), 3)


if __name__ == '__main__':
    unittest.main()
