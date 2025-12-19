from rest_framework.views import APIView
from rest_framework.response import Response
from app.lock.models import Product

class ProductCreateView(APIView):
    def post(self, request):
        name = request.data.get('name')
        price = request.data.get('price')
        remaining_items = request.data.get('remaining_items')
        product = Product.create_product(name, price, remaining_items)
        return Response(product.id)

class ProductPurchaseView(APIView):
    def post(self, request):
        product_id = request.data.get('product_id')
        purchaser = request.user
        amount = request.data.get('amount')
        product = Product.purchase(product_id, purchaser, amount)
        return Response(product.id)

class ProductReleaseView(APIView):
    def post(self, request):
        product_id = request.data.get('product_id')
        purchaser = request.user
        product = Product.release(product_id, purchaser)
        return Response(product.id)