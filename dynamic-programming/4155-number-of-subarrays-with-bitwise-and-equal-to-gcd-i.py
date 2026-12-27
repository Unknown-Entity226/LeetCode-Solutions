"""
Problem Description:
Given an integer array nums, count the non-empty contiguous subarrays
whose bitwise AND of all elements equals their GCD.

Approach:
Use dynamic programming with a dictionary to track the distinct
(bitwise AND, GCD) pairs for subarrays ending at the current index.

1. Initialize a new subarray containing only the current element:
   (x, x).
2. Extend every subarray ending at the previous index by appending x.
3. Update its bitwise AND and GCD:
   - New AND = previous AND & x
   - New GCD = gcd(previous GCD, x)
4. Merge subarrays having identical (AND, GCD) pairs by
   accumulating their frequencies.
5. Add the frequencies of all pairs where AND equals GCD.
6. Move the current dictionary to prev for the next iteration.

Time Complexity: O(n * B * log M)
Reason:
For each element, there are at most B distinct AND values,
where B is the number of bits in the integer representation.
Each state performs a GCD computation taking O(log M) time,
where M is the maximum absolute array value.

Space Complexity: O(B)
Reason:
The dictionaries store only distinct (AND, GCD) states for
subarrays ending at the current position. The number of distinct
AND values is bounded by the number of bits in the integers.
"""

