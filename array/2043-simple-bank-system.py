"""
Problem Description:
Implement a Bank class that manages n accounts and supports three
transactions: transfer, deposit, and withdraw.

A transaction is valid when:
1. All referenced account numbers are between 1 and n.
2. The amount withdrawn or transferred does not exceed the
   source account's available balance.

Return True for successful transactions and False otherwise.

Approach:
1. Store the provided balance array as an instance variable.
2. Implement checkValid() to verify whether an account number
   exists within the valid range.
3. For transfer:
   - Validate both accounts.
   - Check whether the source account has sufficient funds.
   - Deduct money from the source and add it to the destination.
4. For deposit:
   - Validate the account.
   - Add the specified amount to its balance.
5. For withdraw:
   - Validate the account and check available funds.
   - Deduct the specified amount.

All balance modifications are performed only after the required
validation checks succeed.

Time Complexity:
- Initialization: O(1)
- checkValid(): O(1)
- transfer(): O(1)
- deposit(): O(1)
- withdraw(): O(1)

Reason:
Each transaction performs a constant number of array accesses,
comparisons, and arithmetic operations.

Space Complexity: O(1) auxiliary space
Reason:
The class directly maintains the supplied balance array without
creating additional data structures. The stored balance array
occupies O(n) space.
"""

class Bank:

    def __init__(self, balance: list[int]):
        self.balance: list[int] = balance

    def checkValid(self, account: int)->bool:
        return account<=len(self.balance) and account>=1
        
    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if self.checkValid(account1) and self.checkValid(account2) and money<=self.balance[account1-1]:
            self.balance[account1-1] -= money
            self.balance[account2-1] += money
            return True
            
        return False

    def deposit(self, account: int, money: int) -> bool:
        if self.checkValid(account):
            self.balance[account-1] += money
            return True
            
        return False

    def withdraw(self, account: int, money: int) -> bool:
        if self.checkValid(account) and money<=self.balance[account-1]:
            self.balance[account-1] -= money
            return True
            
        return False


# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)
