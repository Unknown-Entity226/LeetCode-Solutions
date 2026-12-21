"""
Problem Description:
Evaluate an arithmetic expression given in Reverse Polish Notation (RPN).
The expression contains integers and the operators +, -, *, and /.
Division must truncate toward zero.

Approach:
1. Initialize an empty stack.
2. Traverse the tokens:
   - If the token is an operand, convert it to an integer and push it.
   - If the token is an operator, pop the two most recent operands.
3. Apply the operator:
   - Addition: n2 + n1
   - Subtraction: n2 - n1
   - Multiplication: n2 * n1
   - Division: truncate n2 / n1 toward zero.
4. Push the calculated result back onto the stack.
5. Return the final value remaining in the stack.

Time Complexity:
O(n), where n is the number of tokens.

Reason:
Every token is processed exactly once. Each stack operation takes O(1) time.

Space Complexity:
O(n).

Reason:
In the worst case, the stack can hold O(n) operands.
"""


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        
        stack = []

        for i in range(len(tokens)):

            if tokens[i] not in ["+", "-", "*", "/"]:
                stack.append(int(tokens[i]))

            else:

                n1 = stack.pop()
                n2 = stack.pop()

                if tokens[i] == "+":
                    stack.append(n1+n2)

                elif tokens[i] == "-":
                    stack.append(n2-n1)

                elif tokens[i] == "*": 
                    stack.append(n1*n2)

                else:
                    stack.append(int(n2/n1))

        return stack[-1]
            


        
