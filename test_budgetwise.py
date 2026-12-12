from budgetwise import recommend

def test_respects_budget():
    assert all(p.price <= 200 for _, p in recommend(200))

def test_category_filter():
    assert all(p.category == "home" for _, p in recommend(1000, "home"))

def test_needs_boost():
    results = recommend(400, "electronics", ["noise cancelling"])
    assert results[0][1].name == "Noise-Cancelling Headphones"
