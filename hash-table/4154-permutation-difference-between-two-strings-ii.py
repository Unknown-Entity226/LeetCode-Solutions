"""
Problem Description:
Given two anagram strings s and t, pair every occurrence of a character
in s with exactly one occurrence of the same character in t.

The cost of pairing indices i and j is |i - j|.
Return the minimum total pairing cost.

Approach:
1. Store the indices of every character in s using a dictionary.
2. Store the indices of every character in t similarly.
3. Since both strings are anagrams, each character has the same
   number of occurrences in both strings.
4. Pair the kth occurrence of each character in s with its kth
   occurrence in t.
5. Add the absolute differences between the paired indices.

Pairing occurrences in their original sorted order minimizes the
total absolute distance. Crossing pairs can always be uncrossed
without increasing the total cost.

Time Complexity: O(n)
Reason: Both strings are traversed once to build the dictionaries.
The final traversal processes each character occurrence exactly once.

Space Complexity: O(n)
Reason: The dictionaries store the indices of all characters
in both strings.
"""

class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:

        s_idx = {}

        for idx, i in enumerate(s):
            
            if i in s_idx:
                s_idx[i].append(idx)

            else:
                s_idx[i] = [idx]

        t_idx = {}
        
        for idx, i in enumerate(t):
            
            if i in t_idx:
                t_idx[i].append(idx)

            else:
                t_idx[i] = [idx]

        diff =0
        
        for i in s_idx:
            
            for idx in range(len(s_idx[i])):

                diff += abs(t_idx[i][idx]-s_idx[i][idx])

        return diff

        
                
                
        
