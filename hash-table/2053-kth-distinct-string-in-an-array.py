"""
Problem Description:
Given an array of strings arr and an integer k, return the kth
string that occurs exactly once in arr.

Distinct strings must be considered in their original order.
If fewer than k distinct strings exist, return an empty string.

Approach:
1. Build a frequency dictionary to count occurrences of each string.
2. Iterate through the dictionary in insertion order.
3. Consider only strings with a frequency of 1.
4. Decrement k for every distinct string encountered.
5. Return the string when k becomes 0.
6. If no such string exists, return an empty string.

Time Complexity: O(n)
Reason: Building the frequency dictionary takes O(n) time.
The second traversal takes O(n) time in the worst case.

Space Complexity: O(n)
Reason: The frequency dictionary can store up to n distinct strings.
"""


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        freq = {}

        for i in arr:
            
            if i in freq:
                freq[i]+=1

            else:
                freq[i] = 1

        for i in freq:

            if k-1>0 and freq[i] == 1:
                k-=1

            elif k-1 == 0 and freq[i] == 1:
                return i

        return ""
