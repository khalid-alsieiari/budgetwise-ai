"""Domain models for BudgetWise AI."""
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Product:
    """A product in the catalog. Prices are in AED."""
    name: str
    category: str
    price: float
    rating: float
    features: tuple = ()
    brand: str = ""
    stock: int = 10
    description: str = ""

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("price cannot be negative")
        if not 0 <= self.rating <= 5:
            raise ValueError("rating must be between 0 and 5")
        object.__setattr__(self, "features", tuple(f.lower() for f in self.features))
        object.__setattr__(self, "category", self.category.lower())

    @property
    def in_stock(self):
        return self.stock > 0

    def matches_need(self, need):
        need = need.lower()
        return any(need in feature for feature in self.features) or need in self.name.lower()

    def to_dict(self):
        return {"name": self.name, "category": self.category, "price": self.price,
                "rating": self.rating, "features": list(self.features),
                "brand": self.brand, "stock": self.stock, "description": self.description}

@dataclass
class UserPreferences:
    """Preferences learned/stated by a user."""
    budget: float = 500.0
    favourite_categories: list = field(default_factory=list)
    needs: list = field(default_factory=list)
    min_rating: float = 0.0
    brands: list = field(default_factory=list)

    def learn_from_purchase(self, product):
        """Update preferences after a purchase (simple preference learning)."""
        if product.category not in self.favourite_categories:
            self.favourite_categories.append(product.category)
        for feature in product.features:
            if feature not in self.needs:
                self.needs.append(feature)
        if product.brand and product.brand not in self.brands:
            self.brands.append(product.brand)

@dataclass
class CartItem:
    product: Product
    quantity: int = 1

    @property
    def subtotal(self):
        return round(self.product.price * self.quantity, 2)
