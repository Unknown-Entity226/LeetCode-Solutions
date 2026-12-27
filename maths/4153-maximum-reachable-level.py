"""
Problem Description:
Given the current level x, fastRate, slowRate, and available time t,
find the maximum achievable level without exceeding 100.

Advancing from level p to p + 1 costs:
- fastRate minutes when p < 70.
- slowRate minutes when p >= 70.

A level is gained only after the full required time has elapsed.

Approach:
Use two loops to simulate level progression.
1. While the current level is below 70, spend fastRate minutes per level.
2. Once level 70 is reached, spend slowRate minutes per level.
3. Stop when insufficient time remains or level 100 is reached.

Time Complexity: O(1)
Reason: At most 100 levels can be gained, regardless of the input size.

Space Complexity: O(1)
Reason: Only the input variables are updated; no additional data structures are used.
"""

class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        
        while x<70 and t-fastRate>=0:

            x+=1
            t-=fastRate


        while x>=70 and x<100 and t-slowRate>=0:

            x+=1
            t-=slowRate

        return x


