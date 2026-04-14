
"""
File: merge_customer_data.py
Author: Keona Truitt
Course: AD 325
Description:
This program merges two sorted lists of customer IDs into one sorted list.
The result is stored in customerData1.

This solution uses an in-place approach and works in O(m + n) time.
"""

def merge(customerData1, m, customerData2, n):
   i = m - 1
   j = n - 1
   k = m + n - 1


   while i >= 0 and j >= 0:
       if customerData1[i] > customerData2[j]:
           customerData1[k] = customerData1[i]
           i -= 1
       else:
           customerData1[k] = customerData2[j]
           j -= 1
       k -= 1


   while j >= 0:
       customerData1[k] = customerData2[j]
       j -= 1
       k -= 1




if __name__ == "__main__":
   customerData1 = [101, 104, 107, 0, 0, 0]
   customerData2 = [102, 105, 108]
   merge(customerData1, 3, customerData2, 3)
   print("Example 1 Output:", customerData1)


   customerData1 = [103]
   customerData2 = []
   merge(customerData1, 1, customerData2, 0)
   print("Example 2 Output:", customerData1)



