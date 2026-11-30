"""
Problem Description:
Return all words that can be typed using characters from only one row
of the American keyboard. The comparison must be case-insensitive.

Approach:
1. Assign each keyboard character a row number using a dictionary.
2. Iterate through each word and convert every character to lowercase.
3. Store the row number of the first character.
4. If any subsequent character belongs to a different row, stop checking
   that word.
5. If the loop completes without a break, append the original word.

Time Complexity:
O(n * m), where n is the number of words and m is the maximum word length.

Reason:
Each character is processed at most once. Building the keyboard dictionary
takes O(26), which is constant.

Space Complexity:
O(1) auxiliary space, excluding the result.

Reason:
The dictionary contains exactly 26 lowercase alphabet characters.
The result list is excluded from auxiliary space.
"""

class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        
        r1 = "qwertyuiop"
        r2 = "asdfghjkl"
        r3 = "zxcvbnm"

        char = {}

        for  i in r1:
            char[i] = 1

        for i in r2:
            char[i] = 2
        
        for i in r3:
            char[i] = 3


        result = []

        for word in words:

            row = -1
            
            for ch in word:

                if row == -1:
                    row = char[ch.lower()]
                
                elif char[ch.lower()]!=row:
                    break
                
            else:
                result.append(word)
                
        return result
