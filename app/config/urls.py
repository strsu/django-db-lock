from django.contrib import admin
from django.urls import path
from app.lock.views_sync import ProductCreateView, ProductPurchaseView, ProductReleaseView
from app.lock.views_async import ProductCreateAsyncView, ProductPurchaseAsyncView, ProductReleaseAsyncView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('product/create/', ProductCreateView.as_view(), name='product_create'),
    path('product/purchase/', ProductPurchaseView.as_view(), name='product_purchase'),
    path('product/release/', ProductReleaseView.as_view(), name='product_release'),
    path('async/product/create/', ProductCreateAsyncView.as_view(), name='async_product_create'),
    path('async/product/purchase/', ProductPurchaseAsyncView.as_view(), name='async_product_purchase'),
    path('async/product/release/', ProductReleaseAsyncView.as_view(), name='async_product_release'),
]
