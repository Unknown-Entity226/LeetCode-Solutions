"""
Problem Description:
Given an array of distinct integers and a list of replacement operations,
replace each occurrence of operations[i][0] with operations[i][1].
Return the modified array after all operations.

Approach:
1. Build a dictionary mapping each number to its index in nums.
2. Iterate through the operations in order.
3. For each operation:
   - Retrieve the index of the old value from the dictionary.
   - Replace the value at that index with the new value.
   - Map the new value to the same index.
4. Return the modified array.

Time Complexity:
O(n + m), where n is the length of nums and m is the number of operations.

Reason:
Building the dictionary takes O(n). Each operation performs a constant-time
dictionary lookup, array update, and dictionary insertion.

Space Complexity:
O(n + m).

Reason:
The dictionary can contain the original n values plus up to m replacement
values. The input array is modified in-place.
"""

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        dic = {val: idx for idx, val in enumerate(nums)}


        for i in operations:

            old = i[0]
            new = i[1]
        
            nums[dic[old]] = new

            dic[new] = dic[old]

        return nums
