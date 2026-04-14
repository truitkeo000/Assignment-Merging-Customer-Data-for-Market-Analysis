# Merge Customer Data

## Overview

In this project, I wrote a Python function that merges two sorted lists of customer IDs into one sorted list.

The result is stored directly in `customerData1`, which already has enough space to hold both lists.

## Problem

We are given:

- `customerData1` → a sorted list with extra space at the end  
- `customerData2` → another sorted list  
- `m` → number of valid elements in `customerData1`  
- `n` → number of elements in `customerData2`  

The goal is to merge both lists into one sorted list inside `customerData1`.

## Approach

I used three pointers:

- One pointer at the end of the valid part of `customerData1`
- One pointer at the end of `customerData2`
- One pointer at the very end of `customerData1`

I compared values from the back and placed the larger value at the end of `customerData1`.

This avoids overwriting values and keeps everything sorted.

## Clarifying Questions

Before solving, I thought about:

- Are both arrays already sorted? (yes)
- Can there be duplicate values? (yes)
- Should the result be stored in `customerData1`? (yes)
- Can one of the arrays be empty? (yes)

## Test Cases

I used Python’s `unittest` to test my code.

### Normal Cases
- Merging two lists of equal size  
- Merging lists with alternating values  
- Merging lists where one starts smaller  

### Edge Cases
- Second list is empty  
- First list has no initial values (`m = 0`)  
- Duplicate values in both lists  

## Time and Space Complexity

- Time Complexity: O(m + n)  
- Space Complexity: O(1) (done in-place, no extra list)

## Files

- `merge_customer_data.py` → main solution  
- `test_merge_customer_data.py` → unit tests  
- `flowchart.md` → simple diagram of how the algorithm works  

## Notes

This was my first time using Python for this type of problem. I learned how to:
- work with arrays and pointers
- write unit tests
- think about edge cases



