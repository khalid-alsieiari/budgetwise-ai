"""Shopping cart and budget cart planner."""
from .models import CartItem
from .recommender import recommend

class Cart:
    def __init__(self, budget=None):
        self.items = []
        self.budget = budget

    def add(self, product, quantity=1):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        for item in self.items:
            if item.product.name == product.name:
                item.quantity += quantity
                return item
        item = CartItem(product, quantity)
        self.items.append(item)
        return item

    def remove(self, name):
        self.items = [i for i in self.items if i.product.name != name]

    def clear(self):
        self.items = []

    @property
    def total(self):
        return round(sum(i.subtotal for i in self.items), 2)

    @property
    def remaining(self):
        return None if self.budget is None else round(self.budget - self.total, 2)

    @property
    def within_budget(self):
        return self.budget is None or self.total <= self.budget

    def summary(self):
        lines = [f"{i.product.name} x{i.quantity} = AED {i.subtotal:.2f}" for i in self.items]
        lines.append(f"Total: AED {self.total:.2f}")
        if self.budget is not None:
            lines.append(f"Remaining budget: AED {self.remaining:.2f}")
        return "\n".join(lines)

def plan_cart(budget, categories, needs=None):
    """Pick the best product per category while staying within total budget.
    Returns (products, remaining_budget)."""
    cart, remaining = [], budget
    for category in categories:
        options = recommend(remaining, category, needs, limit=1)
        if options:
            product = options[0][1]
            cart.append(product)
            remaining -= product.price
    return cart, round(remaining, 2)
