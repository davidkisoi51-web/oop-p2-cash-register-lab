#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        # We call the setter by using self.discount instead of self._discount
        self._discount = 0
        self.discount = discount  
        
        self.total = 0.0
        self.items = []
        self.previous_transactions = []

    # --- Step 3: Properties ---
    @property
    def discount(self):
        """Getter for discount."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """Setter for discount with type and boundary validation."""
        if not isinstance(value, int) or not (0 <= value <= 100):
            print("Not valid discount")
            return
        self._discount = value

    # --- Step 4: Methods ---
    def add_item(self, item, price, quantity=1):
        """Adds an item, updates total, and tracks the transaction."""
        item_total = price * quantity
        self.total += item_total
        
        # Track individual item names in the items array
        for _ in range(quantity):
            self.items.append(item)
            
        # Log to previous transactions
        transaction = {
            "action": "add",
            "item": item,
            "price": price,
            "quantity": quantity,
            "cost_added": item_total
        }
        self.previous_transactions.append(transaction)

    def apply_discount(self):
        """Applies the current discount percentage to the running total."""
        if self._discount == 0:
            print("Discount is 0%. Total remains unchanged.")
            return
            
        discount_amount = self.total * (self._discount / 100.0)
        self.total -= discount_amount
        
        # Track this action so it can be verified or potentially managed later
        self.previous_transactions.append({
            "action": "discount",
            "amount_saved": discount_amount
        })
        print(f"Applied {self._discount}% discount. Saved ${discount_amount:.2f}. New total: ${self.total:.2f}")

    def void_last_transaction(self):
        """Reverses the last action taken on the cash register."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        # Pop the last transaction off the stack
        last_tx = self.previous_transactions.pop()

        if last_tx["action"] == "add":
            # Reverse item additions
            self.total -= last_tx["cost_added"]
            for _ in range(last_tx["quantity"]):
                if last_tx["item"] in self.items:
                    self.items.remove(last_tx["item"])
            print(f"Voided: Added {last_tx['quantity']}x {last_tx['item']}. Total is now ${self.total:.2f}")
            
        elif last_tx["action"] == "discount":
            # Reverse discount application
            self.total += last_tx["amount_saved"]
            print(f"Voided: Discount application. Total reverted back to ${self.total:.2f}")

# --- Sample Test Drive ---
if __name__ == "__main__":
    # Initialize register with a 20% default discount capacity
    register = CashRegister(20)
    
    # 1. Add some items
    register.add_item("Apple", 0.99, 3)
    register.add_item("Milk", 3.49, 1)
    print(f"Items: {register.items}")
    print(f"Subtotal: ${register.total:.2f}\n")
    
    # 2. Void the last transaction (Milk)
    register.void_last_transaction()
    print(f"Items after void: {register.items}\n")
    
    # 3. Apply the discount
    register.apply_discount()
    
    # 4. Voiding the discount application
    register.void_last_transaction()