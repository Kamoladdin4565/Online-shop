from django.urls import path
from main.views import index, products, register, user_login, product_index, product_detail

app_name = 'main'

urlpatterns = [
    path('', index, name='index'),
    path('products/<int:id>/', products, name='products'),
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
    path('product_index/<int:id>/', product_index, name='product_index'),
    path('product_detail/<int:id>/', product_detail, name='product_detail'),
]
