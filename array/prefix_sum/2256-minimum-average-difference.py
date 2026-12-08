"""
Problem Description:
Find the index with the minimum absolute difference between:
1. The floor average of elements from index 0 to i.
2. The floor average of elements from index i+1 to n-1.

If multiple indices have the same minimum difference, return the smallest index.

Approach:
1. Convert nums into a prefix sum array in-place.
2. Traverse every index i.
3. Calculate the left average using the prefix sum up to i.
4. Calculate the right average by subtracting the left prefix sum
   from the total sum. If the right subarray is empty, use 0.
5. Calculate the absolute difference between both averages.
6. Update the minimum difference and its index only when a strictly
   smaller difference is found. This preserves the smallest index
   in case of ties.

Time Complexity:
O(n).

Reason:
Building the prefix sum takes O(n), followed by one O(n) traversal
to calculate the average differences.

Space Complexity:
O(1) auxiliary space.

Reason:
The prefix sums are stored directly in the input array.
No additional data structure proportional to the input size is used.
"""

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        
        n = len(nums)
        # prefix sum

        for i in range(1, n):

            nums[i] = nums[i]+nums[i-1]

        min_diff = nums[n-1]
        idx = 0

        for i in range(n):

            first = nums[i]//(i+1)
            last = (nums[n-1]-nums[i])//(n-i-1) if n-i-1 !=0 else 0

            curr = abs(first-last)

            if curr<min_diff:
                idx =  i

                min_diff = curr

        return idx

    
