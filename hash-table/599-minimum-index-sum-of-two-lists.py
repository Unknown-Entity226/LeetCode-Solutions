"""
Problem Description:
Given two string arrays, find all common strings whose sum of indices
in both arrays is minimum.

Approach:
1. Build dictionaries mapping each string to its index in both arrays.
2. Initialize the minimum index sum to len(list1) + len(list2).
3. Iterate through the strings in the second dictionary.
4. If a string exists in the first dictionary:
   - Calculate the sum of its two indices.
   - If the sum is smaller than the current minimum, update the minimum
     and reset the result list.
   - If the sum equals the current minimum, append the string.
5. Return all strings having the minimum index sum.

Time Complexity:
O(n + m), where n and m are the lengths of list1 and list2.

Reason:
Building both dictionaries takes O(n + m), and iterating through
the second dictionary takes O(m). Dictionary lookups take O(1) average.

Space Complexity:
O(n + m).

Reason:
Two dictionaries store the strings and their corresponding indices.
The result list requires at most O(min(n, m)) additional space.
"""

class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        
        l1 = {i: idx for idx, i in enumerate(list1)}

        l2 ={i: idx for idx, i in enumerate(list2)}

        result = []

        small = len(list1)+len(list2)

        for  i in l2:
            if i in l1:
                
                idx = l1[i]+l2[i]
                if small>idx:
                    small = idx
                    result = [i]
                
                elif small == idx:

                    result.append(i)

        return result
