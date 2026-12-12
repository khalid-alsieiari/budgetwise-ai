"""Backward-compatible entry point + CLI for BudgetWise AI."""
from budgetwise_ai.catalog import CATALOG, CATEGORIES
from budgetwise_ai.models import Product, UserPreferences
from budgetwise_ai.recommender import recommend, explain, recommend_for_user
from budgetwise_ai.search import search, filter_products, sort_products
from budgetwise_ai.cart import Cart, plan_cart

__all__ = ["CATALOG","CATEGORIES","Product","UserPreferences","recommend","explain",
           "recommend_for_user","search","filter_products","sort_products","Cart","plan_cart"]

def main():
    print("BudgetWise AI - Smart Shopping Assistant")
    budget = float(input("Your budget (AED): "))
    category = input(f"Category {CATEGORIES} (blank = any): ") or None
    needs = [n.strip() for n in input("Needs, comma separated: ").split(",") if n.strip()]
    results = recommend(budget, category, needs, limit=5)
    if not results:
        print("No products fit this budget.")
    for score, product in results:
        print(explain(product, budget, needs))

if __name__ == "__main__":
    main()
