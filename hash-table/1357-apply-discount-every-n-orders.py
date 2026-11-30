"""
Problem Description:
Implement a Cashier class that calculates customer bills using product
prices and quantities. Every nth customer receives a percentage discount.

Approach:
Use a hash map to store product IDs and their corresponding prices.

Initialization:
1. Create a dictionary mapping each product ID to its price.
2. Store the discount percentage and the value of n.
3. Initialize a customer counter to zero.

getBill():
1. Increment the customer counter.
2. Calculate the subtotal by multiplying each product's price by its
   purchased quantity.
3. If the customer counter reaches n:
   - Apply the percentage discount.
   - Reset the counter to zero.
4. Return the final bill.

Time Complexity:
- Initialization: O(p), where p is the number of products.
- getBill(): O(k), where k is the number of distinct product entries
  in the customer's bill.

Reason:
Dictionary construction takes O(p). Each bill requires one traversal
of the purchased products, with O(1) average-time dictionary lookups.

Space Complexity: O(p)
Reason: The dictionary stores p product-price mappings. The remaining
instance variables require O(1) space.
"""

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        
        self.list = {products[i]: prices[i] for i in range(len(products))}
        self.discount = discount
        self.n =  n 
        self.cus_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        
        self.cus_count+=1

        bill = 0

        for i in range(len(product)):

            bill+= amount[i]*self.list[product[i]]

        if self.cus_count==self.n:
            bill = bill*((100-self.discount)/100)
            self.cus_count = 0

        return bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
