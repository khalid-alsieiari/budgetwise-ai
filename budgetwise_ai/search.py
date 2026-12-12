"""Search, filtering and sorting."""
from .catalog import CATALOG

def search(keyword, catalog=None):
    pool = catalog if catalog is not None else CATALOG
    k = keyword.lower().strip()
    if not k:
        return list(pool)
    return [p for p in pool if k in p.name.lower() or k in p.category
            or k in p.brand.lower() or any(k in f for f in p.features)]

def filter_products(max_price=None, min_price=None, category=None, min_rating=None, brand=None, catalog=None):
    pool = list(catalog if catalog is not None else CATALOG)
    if max_price is not None: pool = [p for p in pool if p.price <= max_price]
    if min_price is not None: pool = [p for p in pool if p.price >= min_price]
    if category: pool = [p for p in pool if p.category == category.lower()]
    if min_rating is not None: pool = [p for p in pool if p.rating >= min_rating]
    if brand: pool = [p for p in pool if p.brand.lower() == brand.lower()]
    return pool

def sort_products(products, by="rating"):
    keys = {"rating": lambda p: -p.rating, "price_low": lambda p: p.price,
            "price_high": lambda p: -p.price, "name": lambda p: p.name.lower(),
            "value": lambda p: -(p.rating / p.price)}
    if by not in keys:
        raise ValueError(f"unknown sort: {by}")
    return sorted(products, key=keys[by])
