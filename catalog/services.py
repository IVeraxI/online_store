from django.conf import settings
from django.core.cache import cache

from catalog.models import Product


def get_products_from_cache():
    """Возвращает опубликованные товары с низкоуровневым кешированием."""
    if not settings.CACHE_ENABLED:
        return Product.objects.filter(is_published=True)

    key = "products_list"
    products = cache.get(key)
    if products is None:
        products = list(Product.objects.filter(is_published=True))
        cache.set(key, products, 60 * 15)
    return products


def get_products_by_category(category_id):
    """Возвращает опубликованные товары указанной категории с кешем по ключу category_{id}."""
    if not settings.CACHE_ENABLED:
        return Product.objects.filter(category_id=category_id, is_published=True)

    key = f"category_{category_id}"
    products = cache.get(key)
    if products is None:
        products = list(
            Product.objects.filter(category_id=category_id, is_published=True)
        )
        cache.set(key, products, 60 * 15)
    return products
