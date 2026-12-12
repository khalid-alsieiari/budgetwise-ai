import json, tempfile, os
from budgetwise import recommend, search, plan_cart, CATALOG
from budgetwise_ai import Cart, UserPreferences, explain, filter_products, sort_products
from budgetwise_ai.preferences import save_preferences, load_preferences
from budgetwise_ai.recommender import recommend_for_user

def test_respects_budget():
    assert all(p.price <= 200 for _, p in recommend(200))

def test_zero_budget():
    assert recommend(0) == []

def test_category_filter():
    assert all(p.category == "home" for _, p in recommend(1000, "home"))

def test_needs_boost():
    results = recommend(500, "electronics", ["noise cancelling"])
    assert results[0][1].name == "Noise-Cancelling Headphones"

def test_catalog_size():
    assert len(CATALOG) >= 25

def test_search():
    assert search("bluetooth")
    assert search("nonexistent-xyz") == []

def test_filter_and_sort():
    cheap = filter_products(max_price=100)
    assert all(p.price <= 100 for p in cheap)
    ordered = sort_products(cheap, "price_low")
    assert [p.price for p in ordered] == sorted(p.price for p in ordered)

def test_cart():
    cart = Cart(budget=500)
    cart.add(CATALOG[0]); cart.add(CATALOG[0]); cart.add(CATALOG[1])
    assert cart.total == round(CATALOG[0].price*2 + CATALOG[1].price, 2)
    assert cart.within_budget is False or cart.total <= 500
    cart.remove(CATALOG[0].name)
    assert len(cart.items) == 1

def test_plan_cart_within_budget():
    cart, remaining = plan_cart(600, ["electronics", "home"])
    assert sum(p.price for p in cart) <= 600 and remaining >= 0

def test_preferences_learning_and_roundtrip():
    prefs = UserPreferences(budget=400)
    prefs.learn_from_purchase(CATALOG[0])
    assert "electronics" in prefs.favourite_categories
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "prefs.json")
        save_preferences(prefs, path)
        assert load_preferences(path).budget == 400

def test_recommend_for_user_and_explain():
    prefs = UserPreferences(budget=500, needs=["bluetooth"])
    results = recommend_for_user(prefs)
    assert results and "score" in explain(results[0][1], 500, ["bluetooth"])
