"""
Problem Description:
Given a string representing hamsters ('H') and empty positions ('.'),
place the minimum number of food buckets ('B') so every hamster has
at least one bucket in an adjacent position. Return -1 if it is impossible.

Approach:
1. Convert the string into a mutable list.
2. Traverse the list from left to right.
3. For every hamster:
   - If its left position already contains a bucket, it is fed.
   - Otherwise, place a bucket on its right if that position is empty.
   - If the right position is unavailable, place a bucket on its left
     if that position is empty.
   - If neither position is available, return -1.
4. Return the total number of buckets placed.

Time Complexity:
O(n), where n is the length of the string.

Reason:
Each position is visited exactly once, and every check and update
takes constant time.

Space Complexity:
O(n).

Reason:
The string is converted into a list to support in-place bucket placement.
"""


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        
        buckets = 0
        hamsters =  list(hamsters)
        for i in range(len(hamsters)):

            if hamsters[i] == "H":
                
                if i>0 and hamsters[i-1] == "B":
                    pass 

                elif i+1<len(hamsters) and hamsters[i+1] == ".":
                    hamsters[i+1] = "B"
                    buckets+=1

                elif i>0 and hamsters[i-1] == ".":
                    hamsters[i-1] = "B"
                    buckets+=1

                else:
                    return -1

        return buckets

                


