"""
Problem Description:
Choose the maximum number of distinct integers from the range [1, n]
such that:
- No chosen integer appears in banned.
- The sum of chosen integers does not exceed maxSum.

Approach:
1. Convert banned into a set for constant-time membership checks.
2. Iterate through integers from 1 to min(n, maxSum).
3. If the remaining sum is insufficient, return the current count.
4. If the current integer is not banned:
   - Include it in the selection.
   - Increment the count.
   - Subtract it from the remaining sum.
5. Return the total count.

Time Complexity:
O(n + b), where b is the length of banned.

Reason:
Building the set takes O(b), and the greedy traversal processes
at most n integers.

Space Complexity:
O(b).

Reason:
The set stores the banned integers.
"""

class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        

        banned = set(banned)

        int_count = 0

        for i in range(1, min(n+1, maxSum+1)):

            if maxSum <= 0 or maxSum < i:
                return int_count

            if i not in banned:
                int_count+=1

                maxSum -= i

        return int_count

            
