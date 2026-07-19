class CashRegister:
    def __init__(self, discount=0):
        # Handle the property setter securely
        self._discount = 0
        self.discount = discount  
        
        # Requirement: sets an instance variable total to zero on initialization
        self.total = 0.0
        # Requirement: sets an instance variable items to empty list on initialization
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if not isinstance(value, (int, float)) or not (0 <= value <= 100):
            print("Not valid discount")
            return
        self._discount = value

    def add_item(self, title, price, quantity=1):
        """
        Accepts a title and a price and increases the total.
        Also accepts an optional quantity.
        Doesn't forget about the previous total.
        """
        item_total = price * quantity
        self.total += item_total
        
        # Requirement: returns an array containing all items including multiples
        for _ in range(quantity):
            self.items.append(title)
            
        # Log transaction for precise voiding
        transaction = {
            "action": "add",
            "title": title,
            "price": price,
            "quantity": quantity,
            "cost_added": item_total
        }
        self.previous_transactions.append(transaction)

    def apply_discount(self):
        """
        Applies the discount to the total price.
        Reduces the total.
        Prints success message with updated total or an error string if no discount.
        """
        if self._discount == 0:
            # Requirement: prints a string error message that there is no discount to apply
            print("There is no discount to apply.")
            return
            
        discount_amount = self.total * (self._discount / 100.0)
        # Requirement: reduces the total
        self.total -= discount_amount
        
        self.previous_transactions.append({
            "action": "discount",
            "amount_saved": discount_amount
        })
        # Requirement: prints success message with updated total
        print(f"Success! Discount applied. New total is {self.total}")

    def void_last_transaction(self):
        """
        Subtracts the last item from the total.
        Returns the total to 0.0 if all items have been removed.
        """
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_tx = self.previous_transactions.pop()

        if last_tx["action"] == "add":
            # Requirement: subtracts the last item from the total
            self.total -= last_tx["cost_added"]
            
            # Remove from items list
            for _ in range(last_tx["quantity"]):
                if last_tx["title"] in self.items:
                    self.items.remove(last_tx["title"])
            
        elif last_tx["action"] == "discount":
            self.total += last_tx["amount_saved"]

        # Requirement: returns the total to 0.0 if all items have been removed
        if not self.items:
            self.total = 0.0

    # Requirement: returns an array containing all items that have been added
    def get_items(self):
        return self.items