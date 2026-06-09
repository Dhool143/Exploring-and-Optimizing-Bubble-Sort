

import unittest
from bubble_sort import bubble_sort, optimized_bubble_sort


class TestBubbleSort(unittest.TestCase):

    def test_random_array(self):
        self.assertEqual(
            bubble_sort([64, 34, 25, 12, 22, 11, 90]),
            [11, 12, 22, 25, 34, 64, 90]
        )

    def test_sorted_array(self):
        self.assertEqual(
            bubble_sort([1, 2, 3, 4, 5]),
            [1, 2, 3, 4, 5]
        )

    def test_descending_array(self):
        self.assertEqual(
            bubble_sort([5, 4, 3, 2, 1]),
            [1, 2, 3, 4, 5]
        )

    def test_identical_elements(self):
        self.assertEqual(
            bubble_sort([7, 7, 7, 7, 7]),
            [7, 7, 7, 7, 7]
        )

    def test_empty_array(self):
        self.assertEqual(
            bubble_sort([]),
            []
        )

    def test_single_element(self):
        self.assertEqual(
            bubble_sort([10]),
            [10]
        )


if __name__ == "__main__":
    unittest.main()