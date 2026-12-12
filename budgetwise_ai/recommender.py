"""Recommendation engine: transparent scoring, no black box.

Score = rating + needs match + favourite category/brand + value for money.
Every recommendation can be explained with explain().
"""
from .catalog import CATALOG
from .models import UserPreferences

def _score(product, budget, needs, preferences=None):
    score = product.rating * 10
    reasons = [f"rated {product.rating}/5"]
    for need in needs or []:
        if product.matches_need(need):
            score += 8
            reasons.append(f"matches need '{need}'")
    if preferences:
        if product.category in preferences.favourite_categories:
            score += 5; reasons.append("favourite category")
        if product.brand in preferences.brands:
            score += 4; reasons.append(f"preferred brand {product.brand}")
        for need in preferences.needs:
            if product.matches_need(need):
                score += 2
    if budget:
        value = max(0.0, (budget - product.price) / budget)
        score += value * 5
        if value > 0.4:
            reasons.append("good value within budget")
    return round(score, 1), reasons

def recommend(budget, category=None, needs=None, limit=3, preferences=None, catalog=None):
    """Return [(score, product), ...] best first, never above budget."""
    if budget is None or budget <= 0:
        return []
    pool = catalog if catalog is not None else CATALOG
    scored = []
    for product in pool:
        if product.price > budget or not product.in_stock:
            continue
        if category and product.category != category.lower():
            continue
        if preferences and product.rating < preferences.min_rating:
            continue
        score, _ = _score(product, budget, needs, preferences)
        scored.append((score, product))
    scored.sort(key=lambda item: (-item[0], item[1].price))
    return scored[:limit]

def explain(product, budget, needs=None, preferences=None):
    """Human-readable explanation for one recommendation."""
    score, reasons = _score(product, budget, needs, preferences)
    return f"{product.name} (AED {product.price:.0f}, score {score}): " + "; ".join(reasons)

def recommend_for_user(preferences, limit=5):
    """Recommend using stored user preferences."""
    if not isinstance(preferences, UserPreferences):
        raise TypeError("preferences must be UserPreferences")
    category = preferences.favourite_categories[0] if len(preferences.favourite_categories) == 1 else None
    return recommend(preferences.budget, category, preferences.needs, limit, preferences)
