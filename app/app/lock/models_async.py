from app.lock.models import Product, ProductOrder

class ProductAsync(Product):
    @classmethod
    async def create_product(cls, name, price, remaining_items):
        product, created = await cls.objects.aget_or_create(name=name, defaults={"price": price, "remaining_items": remaining_items})
        return product
    
    @classmethod
    async def purchase(cls, product, purchaser, amount):
        ...
    
    @classmethod
    async def release(cls, product, purchaser):
        ...