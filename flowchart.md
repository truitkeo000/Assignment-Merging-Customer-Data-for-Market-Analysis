# Merge Customer Data Flowchart

Start
  |
  v
Set i = m - 1  
Set j = n - 1  
Set k = m + n - 1
  |
  v
Compare customerData1[i] and customerData2[j]
  |
  v
Is customerData1[i] > customerData2[j]?
  |                     |
 Yes                   No
  |                     |
Put value from        Put value from
customerData1[i]      customerData2[j]
into customerData1[k]
  |
  v
Move pointers (i or j, and k)
  |
  v
Repeat until one list is done
  |
  v
Copy any remaining values from customerData2
  |
  v
End



