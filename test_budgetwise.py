from budgetwise import recommend

def test_respects_budget():
    assert all(p.price <= 200 for _, p in recommend(200))

def test_category_filter():
    assert all(p.category == "home" for _, p in recommend(1000, "home"))

def test_needs_boost():
    results = recommend(400, "electronics", ["noise cancelling"])
    assert results[0][1].name == "Noise-Cancelling Headphones"

from budgetwise import search, plan_cart

def test_search():
    assert search("bluetooth")

def test_plan_cart_within_budget():
    cart, remaining = plan_cart(600, ["electronics", "home"])
    assert sum(p.price for p in cart) <= 600
    assert remaining >= 0
