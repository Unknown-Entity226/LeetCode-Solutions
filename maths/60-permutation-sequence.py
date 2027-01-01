"""
Problem Description:
Given integers n and k, return the kth permutation of the numbers
from 1 to n, considering permutations in lexicographical order.

Approach:
Use factorial-based permutation blocks to determine each digit.

1. Precompute factorial values.
2. Maintain c, representing the number of permutations skipped.
3. At each position, calculate the number of permutations possible
   for each available candidate using factorial[n - pos].
4. Iterate through unused numbers in ascending order.
5. If c + required < k, skip the candidate's entire permutation block
   and increment c by required.
6. Otherwise, select the candidate, mark it as used, and move to
   the next position.
7. Construct the final permutation and return it as a string.

Time Complexity: O(n²)
Reason: There are n positions, and each position may scan up to n
candidate numbers.

Space Complexity: O(n)
Reason: The factorial dictionary and used set require O(n) space.
"""

class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        
        factorial ={
        0: 1,
        1: 1,
        2: 2,
        3: 6,
        4: 24,
        5: 120,
        6: 720, 
        7: 5040, 
        8: 40320,
        9: 362880}

        c = 0

        result =  0

        used = set()

        for pos in range(1, n+1):

            required = factorial[n-pos]
            
            for i in range(1, n+1):
                
                if i not in used:
                    
                    if c+required<k:
                        c+=required

                    elif c+required >=k:

                        result = result*10+i
                        used.add(i)
                        break

        return str(result)

