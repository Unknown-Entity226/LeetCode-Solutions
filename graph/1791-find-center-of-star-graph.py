"""
Problem Description:
Given the edges of an undirected star graph with n nodes, find and
return its center node.

A star graph has one center node connected to every other node.
Therefore, the center appears in all n - 1 edges.

Approach:
1. Maintain a frequency dictionary to count how many times each
   node appears in the edges.
2. Traverse the edges and increment the frequency of both endpoints.
3. If either endpoint reaches a frequency equal to len(edges),
   it must be the center node.
4. Return the center immediately.

Time Complexity: O(n)
Reason: There are n - 1 edges, and each edge is processed in O(1)
average time using a hash map.

Space Complexity: O(n)
Reason: In the worst case, the dictionary stores all n nodes.
"""

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        
        freq = {}

        for query in edges:

            i, j = query[0], query[1]

            if i in freq:
                freq[i] += 1
            
            else:
                freq[i] = 1 

            if j in freq:
                freq[j ]+= 1

            else:
                freq[j] = 1

            if freq[i] == len(edges):
                return i
            
            if freq[j] == len(edges):
                return j
            
