"""
Problem Description:
Given an integer timer representing the remaining time on a traffic signal,
return its current state:
- 0: Green
- 30: Orange
- 31 to 90: Red
- Any other value: Invalid

Approach:
Use conditional statements to check the timer against the specified ranges.
Return the corresponding signal state when a condition is satisfied.

Time Complexity: O(1)
Reason: A fixed number of comparisons are performed.

Space Complexity: O(1)
Reason: Only constant extra space is used.
"""

class Solution:
    def trafficSignal(self, timer: int) -> str:
        
        if timer == 0:
            return "Green"

        elif timer == 30:
            return "Orange"

        elif timer>30 and timer<=90:
            return "Red"

        else:
            return "Invalid"
