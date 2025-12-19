from rest_framework.views import APIView
from rest_framework.response import Response
from app.lock.models_async import ProductAsync

class ProductCreateAsyncView(APIView):
    async def post(self, request):
        name = request.data.get('name')
        price = request.data.get('price')
        remaining_items = request.data.get('remaining_items')
        product = await ProductAsync.create_product(name, price, remaining_items)
        return Response(product.id)

class ProductPurchaseAsyncView(APIView):
    async def post(self, request):
        product_id = request.data.get('product_id')
        purchaser = request.user
        amount = request.data.get('amount')
        product = await ProductAsync.purchase(product_id, purchaser, amount)
        return Response(product.id)

class ProductReleaseAsyncView(APIView):
    async def post(self, request):
        product_id = request.data.get('product_id')
        purchaser = request.user
        product = await ProductAsync.release(product_id, purchaser)
        return Response(product.id)