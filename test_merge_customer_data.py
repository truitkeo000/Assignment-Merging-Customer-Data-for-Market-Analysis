"""
File: test_merge_customer_data.py
Author: Keona Truitt
Course: AD 325
Description:
This file contains unit tests for the merge_customer_data function.
It tests both normal cases and edge cases using Python's unittest framework.
"""

import unittest
from merge_customer_data import merge

class TestMergeCustomerData(unittest.TestCase):


   def test_normal_case_1(self):
       customerData1 = [101, 104, 107, 0, 0, 0]
       customerData2 = [102, 105, 108]
       merge(customerData1, 3, customerData2, 3)
       self.assertEqual(customerData1, [101, 102, 104, 105, 107, 108])


   def test_normal_case_2(self):
       customerData1 = [1, 3, 5, 0, 0, 0]
       customerData2 = [2, 4, 6]
       merge(customerData1, 3, customerData2, 3)
       self.assertEqual(customerData1, [1, 2, 3, 4, 5, 6])


   def test_normal_case_3(self):
       customerData1 = [2, 4, 7, 0, 0, 0]
       customerData2 = [1, 3, 8]
       merge(customerData1, 3, customerData2, 3)
       self.assertEqual(customerData1, [1, 2, 3, 4, 7, 8])


   def test_edge_case_customerData2_empty(self):
       customerData1 = [103]
       customerData2 = []
       merge(customerData1, 1, customerData2, 0)
       self.assertEqual(customerData1, [103])


   def test_edge_case_customerData1_empty(self):
       customerData1 = [0]
       customerData2 = [5]
       merge(customerData1, 0, customerData2, 1)
       self.assertEqual(customerData1, [5])


   def test_edge_case_duplicates(self):
       customerData1 = [1, 2, 2, 0, 0, 0]
       customerData2 = [2, 2, 3]
       merge(customerData1, 3, customerData2, 3)
       self.assertEqual(customerData1, [1, 2, 2, 2, 2, 3])


   def test_edge_case_all_second_smaller(self):
       customerData1 = [5, 6, 7, 0, 0, 0]
       customerData2 = [1, 2, 3]
       merge(customerData1, 3, customerData2, 3)
       self.assertEqual(customerData1, [1, 2, 3, 5, 6, 7])


   def test_edge_case_all_second_larger(self):
       customerData1 = [1, 2, 3, 0, 0, 0]
       customerData2 = [4, 5, 6]
       merge(customerData1, 3, customerData2, 3)
       self.assertEqual(customerData1, [1, 2, 3, 4, 5, 6])




if __name__ == "__main__":
   unittest.main()

