from django.urls import path
from .views import ProductList, ProductDetail

urlpatterns = [
    # Menerima request ke /products dan /products/
    path('products', ProductList.as_view(), name='product-list-no-slash'),
    path('products/', ProductList.as_view(), name='product-list'),
    path('products/<uuid:pk>/', ProductDetail.as_view(), name='product-detail'),
]
