"""Product catalog for BudgetWise AI (prices in AED)."""
from .models import Product

CATALOG = [
    Product('Noise-Cancelling Headphones', 'electronics', 349, 4.7, ('bluetooth', 'noise cancelling', 'battery'), brand='SoundCore'),
    Product('Wireless Earbuds', 'electronics', 149, 4.4, ('bluetooth', 'compact', 'battery'), brand='SoundCore'),
    Product('Smart Watch', 'electronics', 599, 4.6, ('fitness', 'notifications', 'battery', 'water resistant'), brand='FitTrack'),
    Product('Mechanical Keyboard', 'electronics', 279, 4.8, ('typing', 'rgb', 'bluetooth'), brand='KeyLab'),
    Product('Budget Smartphone', 'electronics', 799, 4.3, ('camera', 'battery', '5g'), brand='Nova'),
    Product('Flagship Smartphone', 'electronics', 2799, 4.8, ('camera', '5g', 'oled', 'fast charging'), brand='Nova'),
    Product('Gaming Mouse', 'electronics', 199, 4.6, ('rgb', 'wireless', 'ergonomic'), brand='KeyLab'),
    Product('USB-C Hub', 'electronics', 129, 4.4, ('usb-c', 'hdmi', 'compact'), brand='PortPlus'),
    Product('Power Bank 20000mAh', 'electronics', 119, 4.5, ('battery', 'fast charging', 'usb-c'), brand='PortPlus'),
    Product('Bluetooth Speaker', 'electronics', 229, 4.6, ('bluetooth', 'water resistant', 'battery'), brand='SoundCore'),
    Product('Laptop Stand', 'accessories', 89, 4.4, ('ergonomic', 'aluminium'), brand='DeskPro'),
    Product('Laptop Backpack', 'accessories', 129, 4.5, ('laptop', 'water resistant'), brand='TravelMax'),
    Product('Wireless Charger', 'accessories', 79, 4.2, ('wireless', 'fast charging'), brand='PortPlus'),
    Product('Phone Case', 'accessories', 49, 4.1, ('protection', 'compact'), brand='Nova'),
    Product('Sunglasses', 'fashion', 159, 4.3, ('uv protection', 'lightweight'), brand='SunStyle'),
    Product('Running Shoes', 'fashion', 299, 4.6, ('comfort', 'lightweight', 'breathable'), brand='RunFast'),
    Product('Casual Sneakers', 'fashion', 249, 4.4, ('comfort', 'daily'), brand='RunFast'),
    Product('Winter Jacket', 'fashion', 399, 4.5, ('warm', 'water resistant'), brand='NorthWear'),
    Product('Coffee Maker', 'home', 249, 4.5, ('espresso', 'compact'), brand='HomeBrew'),
    Product('Air Fryer', 'home', 329, 4.7, ('healthy', 'easy clean', 'family'), brand='HomeBrew'),
    Product('Desk Lamp', 'home', 99, 4.3, ('led', 'adjustable', 'usb-c'), brand='DeskPro'),
    Product('Office Chair', 'home', 649, 4.6, ('ergonomic', 'adjustable', 'comfort'), brand='DeskPro'),
    Product('Water Bottle 1L', 'fitness', 59, 4.4, ('bpa free', 'lightweight'), brand='FitTrack'),
    Product('Yoga Mat', 'fitness', 89, 4.5, ('non slip', 'lightweight'), brand='FitTrack'),
    Product('Dumbbell Set', 'fitness', 349, 4.6, ('adjustable', 'home gym'), brand='PowerFit'),
    Product('Resistance Bands', 'fitness', 69, 4.3, ('home gym', 'compact'), brand='PowerFit'),
    Product('Skincare Set', 'beauty', 179, 4.4, ('vitamin c', 'daily'), brand='GlowLab'),
    Product('Electric Toothbrush', 'beauty', 199, 4.6, ('battery', 'timer', 'water resistant'), brand='GlowLab'),
    Product('Board Game', 'toys', 119, 4.7, ('family', 'strategy'), brand='PlayBox'),
    Product('Building Blocks Set', 'toys', 159, 4.8, ('creative', 'kids', 'family'), brand='PlayBox'),
]

CATEGORIES = sorted({p.category for p in CATALOG})

def by_category(category):
    return [p for p in CATALOG if p.category == category.lower()]

def cheapest(category=None):
    pool = by_category(category) if category else CATALOG
    return min(pool, key=lambda p: p.price) if pool else None

def most_expensive(category=None):
    pool = by_category(category) if category else CATALOG
    return max(pool, key=lambda p: p.price) if pool else None
