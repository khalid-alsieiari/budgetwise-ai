"""BudgetWise AI - smart shopping assistant.
Recommends products by budget, category and needs using a transparent scoring model.
"""
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    category: str
    price: float
    rating: float
    features: list

CATALOG = [
    Product("Noise-Cancelling Headphones", "electronics", 349, 4.7, ["bluetooth", "noise cancelling", "battery"]),
    Product("Wireless Earbuds", "electronics", 149, 4.4, ["bluetooth", "compact"]),
    Product("Smart Watch", "electronics", 599, 4.6, ["fitness", "notifications", "battery"]),
    Product("Laptop Backpack", "accessories", 129, 4.5, ["laptop", "water resistant"]),
    Product("Mechanical Keyboard", "electronics", 279, 4.8, ["typing", "rgb", "bluetooth"]),
    Product("Budget Smartphone", "electronics", 799, 4.3, ["camera", "battery", "5g"]),
    Product("Running Shoes", "fashion", 299, 4.6, ["comfort", "lightweight"]),
    Product("Coffee Maker", "home", 249, 4.5, ["espresso", "compact"]),
]

def recommend(budget, category=None, needs=None, limit=3):
    needs = [n.lower() for n in (needs or [])]
    scored = []
    for p in CATALOG:
        if p.price > budget:
            continue
        if category and p.category != category.lower():
            continue
        score = p.rating * 10
        score += sum(8 for n in needs if any(n in f for f in p.features))
        score += max(0, (budget - p.price) / budget) * 5  # value for money
        scored.append((round(score, 1), p))
    return sorted(scored, reverse=True, key=lambda x: x[0])[:limit]

if __name__ == "__main__":
    budget = float(input("Your budget (AED): "))
    category = input("Category (electronics/accessories/fashion/home, blank = any): ") or None
    needs = input("Needs, comma separated (e.g. bluetooth,battery): ").split(",")
    for score, p in recommend(budget, category, [n.strip() for n in needs if n.strip()]):
        print(f"{p.name} - AED {p.price:.0f} - rating {p.rating} - match score {score}")
