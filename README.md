Exploring and Optimizing Bubble Sort

Overview

This project implements and analyzes the Bubble Sort algorithm in Python. Two versions of the algorithm were developed:

1. Basic Bubble Sort
2. Optimized Bubble Sort

The optimized version improves performance by detecting when the list is already sorted and stopping early.

Files

* bubble_sort.py – Contains the basic and optimized Bubble Sort implementations.
* test_bubble_sort.py – Contains unit tests for validating the algorithms.
* README.md – Project documentation.

Bubble Sort Algorithm

Bubble Sort repeatedly compares adjacent elements and swaps them when they are in the wrong order. After each pass, the largest unsorted element moves to its correct position.

Basic Bubble Sort

The basic version performs all passes regardless of whether the list becomes sorted before completion.

Optimized Bubble Sort

The optimized version uses a swapped flag. If no swaps occur during a pass, the algorithm stops early because the list is already sorted.

Test Cases

The following test cases were used:

Normal Cases

1. Random Array
    * Input: [64, 34, 25, 12, 22, 11, 90]
    * Output: [11, 12, 22, 25, 34, 64, 90]
2. Already Sorted Array
    * Input: [1, 2, 3, 4, 5]
    * Output: [1, 2, 3, 4, 5]
3. Descending Order Array
    * Input: [5, 4, 3, 2, 1]
    * Output: [1, 2, 3, 4, 5]

Edge Cases

4. Identical Elements
    * Input: [7, 7, 7, 7, 7]
    * Output: [7, 7, 7, 7, 7]
5. Empty Array
    * Input: []
    * Output: []
6. Single Element Array
    * Input: [10]
    * Output: [10]

All test cases passed successfully using Python’s unittest framework.

Complexity Analysis

Time Complexity

Case	Complexity
Best Case (Optimized)	O(n)
Average Case	O(n²)
Worst Case	O(n²)

Space Complexity

Bubble Sort has a space complexity of:

O(1)

It is considered an in-place sorting algorithm because it sorts the list without requiring additional memory proportional to the input size.

Stability

Bubble Sort is a stable sorting algorithm because equal elements maintain their original relative order after sorting.

Running the Program

Run the tests using:

python3 test_bubble_sort.py

or

python3 -m unittest test_bubble_sort.py

Results

All six test cases passed successfully, confirming the correctness of both the basic and optimized Bubble Sort implementations.

