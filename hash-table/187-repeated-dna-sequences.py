"""
Problem Description:
Given a DNA string containing 'A', 'C', 'G', and 'T', find all
10-character-long substrings that occur more than once.

Approach:
1. Initialize a dictionary to store the frequency of each 10-character substring.
2. Use a sliding window of fixed size 10.
3. Iterate through the string, extracting the substring from left to right.
4. Increment its frequency in the dictionary.
5. Move the left pointer forward to maintain a window size of 10.
6. Return all substrings whose frequency is greater than one.

Time Complexity:
O(n), where n is the length of the DNA string.

Reason:
There are at most n-9 windows. Each substring extraction takes O(10),
which is constant because the window size is fixed.

Space Complexity:
O(n).

Reason:
The dictionary can store up to n-9 distinct 10-character substrings.
"""

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        
        dna = {}

        left = 0
        
        for right in range(9, len(s)):
            
            strand = s[left: right+1]

            if strand in dna:
                dna[strand]+=1

            else:
                dna[strand]=1

            left+=1

        result = [i for i  in dna if dna[i]>1]

        return result

